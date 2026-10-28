"""Bundle only the selected P05 trial plates; retain studies in the repository."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import zipfile


CAD = Path(__file__).resolve().parents[1]
TRIAL = CAD / "prototypes/P05-cleanup"


def main():
    selection = json.loads((TRIAL / "evidence/print-selection.json").read_text())
    layouts = json.loads((TRIAL / "evidence/plate-layouts.json").read_text())
    payload = {}

    def add(path, destination=None):
        payload[destination or str(path.relative_to(TRIAL))] = path.read_bytes()

    for plate in selection["plates"]:
        code = plate["code"]
        assert code in ("NFC", "B4_X")
        for directory, extension in (("print", ".gcode.3mf"),
                                     ("print", ".gcode"),
                                     ("projects", ".3mf")):
            add(TRIAL / directory / f"{code}_X1C_PLA_04{extension}")
        add(TRIAL / "images" / f"{code}-plate_1.png")
        for name in {item["name"] for item in layouts[code]}:
            add(TRIAL / "stl" / f"{name}.stl")
        sliced = payload[f"print/{code}_X1C_PLA_04.gcode.3mf"]
        assert hashlib.sha256(sliced).hexdigest() == plate["sha256"]
        assert hashlib.sha256(payload[f"print/{code}_X1C_PLA_04.gcode"]).hexdigest() == plate["gcode_sha256"]

    add(TRIAL / "native/AgentDock_P05_A43_ButtonAssembly.f3d")
    add(CAD / "prototypes/R29-integrable/native/N3_assembly.f3d", "native/N3_assembly.f3d")
    add(CAD / "references/NKK_FB.pdf", "references/NKK_FB.pdf")
    for name in ("P05_button_assembly.png",):
        add(TRIAL / "images" / name)
    for name in ("TEST_RECORD.md", "TEST_RECORD.zh-CN.md", "SOURCE_NOTICES.md"):
        add(TRIAL / name)
    for path in sorted((TRIAL / "profiles").glob("*.json")):
        add(path)
    for name in ("design.json", "mesh-qa.json", "toolpath-qa.json",
                 "profile-provenance.json", "print-selection.json"):
        add(TRIAL / "evidence" / name)

    # Repository studies remain linked from Git; the portable print instructions
    # must not send a lab user to a missing file or an unselected orientation.
    for zh in (False, True):
        suffix = ".zh-CN.md" if zh else ".md"
        name = "README" + suffix
        text = (TRIAL / name).read_text()
        text = re.sub(r" · \[(?:Design review|设计复盘)\]\([^)]*\)", "", text)
        text = text.replace("../R29-integrable/native/N3_assembly.f3d", "native/N3_assembly.f3d")
        text = text.replace("../../CLOUD_INDEX", "CLOUD_INDEX")
        text = re.sub(r", \[A43 print parts\]\([^)]*\)", "", text)
        text = re.sub(r"、\[A43打印零件\]\([^)]*\)", "", text)
        text = text.replace("The print-parts native includes unselected study alternatives; use the selected projects above for printing.",
                            "The print-parts study native is retained in Git/Fusion, excluded from this selected package; use the projects above for printing.")
        text = text.replace("打印零件原生档含未选中的研究朝向，打印以本页两个工程为准。",
                            "含未选研究朝向的打印零件原生档仅留Git／Fusion，不放入本选择包；打印以本页两个工程为准。")
        payload[name] = text.encode()

    cloud = json.loads((CAD / "registry/fusion-cloud-map.json").read_text())
    rows = cloud["files"]
    if isinstance(rows, dict):
        rows = list(rows.values())
    chosen = [row for row in rows if any(target in json.dumps(row) for target in (
        "AgentDock_R30_A43_PrintCleanSupports", "AgentDock_P05_A43_ButtonAssembly", "N3_assembly.f3d"))]
    payload["evidence/selected-cloud-records.json"] = (json.dumps(chosen, indent=2) + "\n").encode()
    for zh in (False, True):
        name = "CLOUD_INDEX.zh-CN.md" if zh else "CLOUD_INDEX.md"
        text = "# Fusion private review / Fusion私有审阅\n\n"
        text += "Project: AgentDock → CAD Review. Search for `AgentDock_R30_A43_PrintCleanSupports`, `AgentDock_P05_A43_ButtonAssembly` or `N3_assembly`. Authentication is required; these are not public shares. / 以上为私有项目文件，需要登录，不是公开分享。\n\n"
        text += "[Recorded cloud IDs, versions and URLs / 云端记录](evidence/selected-cloud-records.json)\n\n[Print instructions / 打印说明](README.zh-CN.md)\n"
        payload[name] = text.encode()
    counts = {code: dict(Counter(x["name"] for x in layouts[code])) for code in ("NFC", "B4_X")}
    payload["evidence/selected-parts.json"] = (json.dumps(counts, indent=2) + "\n").encode()
    payload["START-HERE.txt"] = (
        "AgentDock P05 / A43 — conditional X1 Carbon trial, 2026-10-28\n"
        "先读 README.zh-CN.md。只打印 NFC 和 B4_X 两盘，各一次。\n"
        "Read README.md. Print NFC and B4_X once each, not both G-code formats.\n"
        "X1 Carbon / 0.4 mm / PLA / Textured PEI only; confirm material and bed.\n"
        "If the setup differs, use projects/ and re-slice. No printer has been started.\n"
        "2 plates, 25 instances incl. 2 spare springs; estimate 74.82 g / 7:03:54.\n"
        "This is not the whole dock and not a physical acceptance.\n"
        "Record cleanup, assembly and operation in TEST_RECORD, then stop for review.\n"
        "不打印P04、旧P1S或整框研究；完成试印和记录后评审，不追加机构。\n"
    ).encode()

    # Verify portable Markdown links before creating the archive.
    errors = []
    for name, raw in payload.items():
        if not name.endswith(".md"):
            continue
        for target in re.findall(r"\]\(([^)]+)\)", raw.decode()):
            if "://" in target or target.startswith("#"):
                continue
            target = target.split("#", 1)[0]
            if target not in payload:
                errors.append((name, target))
    assert not errors, errors
    hashes = {name: hashlib.sha256(raw).hexdigest() for name, raw in sorted(payload.items())}
    payload["SHA256SUMS.txt"] = "".join(f"{sha}  {name}\n" for name, sha in hashes.items()).encode()
    output = CAD / "deliverables/AgentDock_P05_A43_X1C_PLA_04.zip"
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, raw in sorted(payload.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 10, 28, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, raw)
    with zipfile.ZipFile(output) as archive:
        assert archive.testzip() is None
        for name, sha in hashes.items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == sha
    report = {"file": str(output.relative_to(CAD)), "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
              "bytes": output.stat().st_size, "payload_count": len(payload), "payload_hashes_verified": True,
              "markdown_links_portable": True, "selected_plates": ["NFC", "B4_X"],
              "physical_validation": False}
    (TRIAL / "evidence/package-qa.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
