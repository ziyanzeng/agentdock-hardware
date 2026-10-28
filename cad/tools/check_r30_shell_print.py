"""Check shell study toolpaths, including finite-width bed and exclusion margins."""
from pathlib import Path
import hashlib
import json
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from study_r30_frame_print import load_helper

CAD = Path(__file__).resolve().parents[1]
OUT = CAD / 'assemblies/R30-serviceable/manufacturing/P03-shell-study'


def inspect(path, orientation):
    name = orientation['name']
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        raw = z.read('Metadata/plate_1.gcode')
        assert hashlib.md5(raw).hexdigest() == z.read('Metadata/plate_1.gcode.md5').decode().strip().lower()
        settings = json.loads(z.read('Metadata/project_settings.config'))
        bbox = json.loads(z.read('Metadata/plate_1.json'))
        meta = {r.attrib['key']: r.attrib['value'] for r in ET.fromstring(z.read('Metadata/slice_info.config')).find('plate').findall('metadata')}
        for image in ('plate_1.png', 'top_1.png'):
            (OUT / 'images' / (name + '-' + image)).write_bytes(z.read('Metadata/' + image))
    expected = {'printer_model': 'Bambu Lab P1S', 'nozzle_diameter': ['0.4'], 'filament_type': ['PLA'],
                'curr_bed_type': 'Textured PEI Plate', 'layer_height': '0.16', 'enable_support': '1',
                'brim_width': '3', 'wall_loops': '4', 'sparse_infill_density': '25%'}
    mismatch = {k: settings.get(k) for k, v in expected.items() if settings.get(k) != v}
    cli = json.loads((OUT / 'evidence/cli-output' / name / 'result.json').read_text())
    helper = load_helper('check_s01_toolpaths')
    helper.OUT = OUT
    segments = helper.paths(raw.decode())
    lo, hi = [float('inf')] * 3, [float('-inf')] * 3
    excluded = 0
    lengths = Counter()
    for s in segments:
        for x, y in s['points']:
            for axis, v in enumerate((x, y, s['z'])):
                radius = s['width'] / 2 if axis < 2 else 0
                lo[axis] = min(lo[axis], v - radius)
                hi[axis] = max(hi[axis], v + radius)
        for a, b in zip(s['points'], s['points'][1:]):
            lengths[s['role']] += ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5
            # Conservative expanded segment box: no part extrusion may touch
            # the profile's front-left 18 x 28 mm exclusion region.
            if min(a[0], b[0]) - s['width'] / 2 < 18 and min(a[1], b[1]) - s['width'] / 2 < 28:
                excluded += 1
    zs = sorted({s['z'] for s in segments})
    for target in (.2, 3.08, 6.44):
        height = min(zs, key=lambda z: abs(z - target))
        helper.svg(name, segments, height, bbox['bbox_all'], name + f'-layer-{height:.2f}.svg')
    feature_times = cli['sliced_plates'][0]['feature_type_times']
    warnings = cli['sliced_plates'][0]['warning_message']
    passed = (not mismatch and cli['return_code'] == 0 and meta['outside'] == 'false'
              and len(bbox['bbox_objects']) == 1 and min(lo) >= 0 and max(hi) <= 256
              and excluded == 0 and warnings == '')
    return {'part': orientation['part'], 'orientation': name, 'pass': passed,
            'file': str(path.relative_to(CAD)), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'gcode_sha256': hashlib.sha256(raw).hexdigest(), 'md5_verified': True,
            'profile_expected': expected, 'profile_mismatch': mismatch,
            'object_count': len(bbox['bbox_objects']), 'outside': meta['outside'], 'warnings': warnings,
            'print_seconds': int(meta['prediction']), 'grams': float(meta['weight']),
            'support_used': meta['support_used'],
            'support_feature_seconds': sum(v for k, v in feature_times.items() if k.startswith('Support')),
            'extrusion_width_bounds_mm': [lo, hi],
            'xy_bed_margin_mm': min(lo[0], lo[1], 256-hi[0], 256-hi[1]),
            'excluded_region_segment_boxes': excluded,
            'role_path_lengths_mm': dict(lengths), 'extrusion_z_plane_count': len(zs),
            'physical_validation': False, 'support_removal_validated': False}


def main():
    orientations = json.loads((OUT / 'evidence/orientations.json').read_text())['orientations']
    results = []
    for orientation in orientations:
        results.append(inspect(OUT / 'sliced-study' / (orientation['name'] + '_study.gcode.3mf'), orientation))
        print({k: results[-1][k] for k in ('orientation', 'pass', 'grams', 'print_seconds', 'xy_bed_margin_mm')}, flush=True)
    selected = []
    for part in sorted({r['part'] for r in results}):
        valid = [r for r in results if r['part'] == part and r['pass']]
        if valid:
            selected.append(min(valid, key=lambda r: (r['grams'], r['print_seconds']))['orientation'])
    report = {'pass': all(r['pass'] for r in results), 'orientations': results,
              'lowest_material_candidates': selected,
              'selection_is_physical_release': False,
              'scope': 'Six shell parts; main part/support/brim extrusion after CHANGE_LAYER. Startup purge, adhesion, removal forces, anisotropy, warping and physical fit are not validated.'}
    (OUT / 'evidence/toolpath-qa.json').write_text(json.dumps(report, indent=2) + '\n')
    assert report['pass'], 'Inspect retained failing rows before choosing a print layout'


if __name__ == '__main__':
    main()
