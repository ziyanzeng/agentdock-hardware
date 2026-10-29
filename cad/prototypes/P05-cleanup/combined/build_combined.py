"""Translate the two approved plate layouts onto one plate without changing parts."""
from collections import Counter
import copy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

OUT = Path(__file__).resolve().parent
SOURCE = OUT.parent
CAD = SOURCE.parents[1]
NAME = "P05_NFC_BUTTON_X1C_PLA_04"
NS = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
ET.register_namespace("", NS[1:-1])


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare():
    for directory in ("inputs", "projects", "print", "profiles", "evidence", "images"):
        (OUT / directory).mkdir(exist_ok=True)
    for path in (SOURCE / "profiles").glob("*.json"):
        shutil.copy2(path, OUT / "profiles" / path.name)
    profiles = json.loads((OUT / "profiles/process-supported.json").read_text())
    assert profiles["print_sequence"] == "by layer"
    layouts = json.loads((SOURCE / "evidence/plate-layouts.json").read_text())
    mesh_rows = json.loads((SOURCE / "evidence/mesh-qa.json").read_text())["files"]
    sizes = {row["file"].removesuffix(".stl"): row["max_mm"] for row in mesh_rows}
    instances = []
    hashes = {}
    for code in ("NFC", "B4_X"):
        path = SOURCE / "inputs" / (code + ".3mf")
        hashes[str(path.relative_to(CAD))] = sha(path)
        with zipfile.ZipFile(path) as archive:
            members = {n: archive.read(n) for n in archive.namelist()}
        root = ET.fromstring(members["3D/3dmodel.model"])
        objects = {o.attrib["id"]: o for o in root.find(NS + "resources")}
        items = list(root.find(NS + "build"))
        assert len(items) == len(layouts[code])
        for item, layout in zip(items, layouts[code]):
            obj = objects[item.attrib["objectid"]]
            assert obj.attrib["name"] == layout["name"]
            instances.append((obj, item, layout))
    assert len(instances) == 25
    instances.sort(key=lambda row: sizes[row[2]["name"]][1], reverse=True)
    result = ET.Element(NS + "model", {"unit": "millimeter"})
    ET.SubElement(result, NS + "metadata", {"name": "Title"}).text = NAME
    resources = ET.SubElement(result, NS + "resources")
    build = ET.SubElement(result, NS + "build")
    x, y, row_height = 25.0, 35.0, 0.0
    rows = []
    for index, (obj, item, old) in enumerate(instances, 1):
        name = old["name"]
        width, depth, height = sizes[name]
        if x + width > 235:
            x, y, row_height = 25.0, y + row_height + 8, 0.0
        assert y + depth < 240
        obj = copy.deepcopy(obj)
        obj.set("id", str(index))
        resources.append(obj)
        transform = [float(v) for v in item.attrib["transform"].split()]
        before = transform.copy()
        transform[9] += x - old["xy_mm"][0]
        transform[10] += y - old["xy_mm"][1]
        assert transform[:9] == before[:9] and transform[11] == before[11]
        ET.SubElement(build, NS + "item", {
            "objectid": str(index), "transform": " ".join(f"{v:.8f}" for v in transform)})
        rows.append({"name": name, "xy_mm": [x, y], "size_mm": sizes[name],
                     "source_xy_mm": old["xy_mm"], "transform": transform})
        x += width + 8
        row_height = max(row_height, depth)
    # Keep an eight millimetre envelope gap: unchanged 3 mm brims fit between parts.
    for i, a in enumerate(rows):
        for b in rows[i + 1:]:
            ax, ay = a["xy_mm"]; bx, by = b["xy_mm"]
            aw, ad, _ = a["size_mm"]; bw, bd, _ = b["size_mm"]
            assert (ax + aw + 7.999 <= bx or bx + bw + 7.999 <= ax or
                    ay + ad + 7.999 <= by or by + bd + 7.999 <= ay)
    members["3D/3dmodel.model"] = ET.tostring(result, encoding="utf-8", xml_declaration=True)
    with zipfile.ZipFile(OUT / "inputs" / (NAME + ".3mf"), "w", zipfile.ZIP_DEFLATED) as archive:
        for name, raw in members.items():
            archive.writestr(name, raw)
    report = {"source_files": hashes, "instances": rows, "count": 25,
              "quantities": dict(Counter(row["name"] for row in rows)),
              "geometry_unchanged": True, "orientation_unchanged": True,
              "minimum_envelope_gap_mm": 8, "sequence": "by layer",
              "profiles_sha256": {p.name: sha(p) for p in (OUT / "profiles").glob("*.json")}}
    (OUT / "evidence/layout.json").write_text(json.dumps(report, indent=2) + "\n")
    print("Packed 25 unchanged instances; last Y =", y + row_height, flush=True)


def slice_plate():
    records = []
    for sliced in (False, True):
        kind = "print" if sliced else "projects"
        name = NAME + (".gcode.3mf" if sliced else ".3mf")
        job = OUT / "evidence/cli-output" / kind
        job.mkdir(parents=True, exist_ok=True)
        command = ["/Applications/BambuStudio.app/Contents/MacOS/BambuStudio",
                   "--datadir", "/tmp/agentdock-p05-combined-config", "--debug", "2",
                   "--load-settings", str(OUT / "profiles/machine.json") + ";" + str(OUT / "profiles/process-supported.json"),
                   "--load-filaments", str(OUT / "profiles/filament.json"),
                   "--curr-bed-type", "Textured PEI Plate", "--arrange", "0", "--orient", "0"]
        if sliced:
            command += ["--slice", "0"]
        command += ["--outputdir", str(job), "--export-3mf", name, str(OUT / "inputs" / (NAME + ".3mf"))]
        with (OUT / "evidence" / (kind + ".log")).open("w") as log:
            proc = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT)
        records.append({"command": command, "returncode": proc.returncode})
        (OUT / "evidence/slice-commands.json").write_text(json.dumps(records, indent=2) + "\n")
        print(kind, proc.returncode, flush=True)
        if proc.returncode:
            raise SystemExit(proc.returncode)
        shutil.move(str(job / name), str(OUT / kind / name))


def verify():
    sys.path.insert(0, str(CAD / "tools"))
    from check_p02_print import inspect
    path = OUT / "print" / (NAME + ".gcode.3mf")
    qa = inspect(OUT, path, 25, "COMBINED", "Bambu Lab X1 Carbon")
    result = json.loads((OUT / "evidence/cli-output/print/result.json").read_text())
    assert result["return_code"] == 0
    plate = result["sliced_plates"][0]
    assert plate["warning_message"] == "", plate["warning_message"]
    with zipfile.ZipFile(path) as archive:
        settings = json.loads(archive.read("Metadata/project_settings.config"))
        assert settings["print_sequence"] == "by layer"
        raw = archive.read("Metadata/plate_1.gcode")
        (OUT / "print" / (NAME + ".gcode")).write_bytes(raw)
    qa.update(digital_checks_pass=True, warning_message="", print_sequence="by layer",
              total_instances=25, physical_validation=False,
              difference_from_two_plates={"grams": round(qa["grams"] - 74.82, 2),
                                          "seconds": qa["print_seconds"] - 25434},
              visual_review_pending=True)
    (OUT / "evidence/toolpath-qa.json").write_text(json.dumps(qa, indent=2) + "\n")
    print(json.dumps({k: qa[k] for k in ("object_count", "grams", "print_seconds", "extrusion_width_bounds_mm", "difference_from_two_plates")}, indent=2))


if __name__ == "__main__":
    {"prepare": prepare, "slice": slice_plate, "verify": verify}[sys.argv[1]]()
