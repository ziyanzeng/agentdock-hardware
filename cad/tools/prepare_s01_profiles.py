"""Resolve official preset inheritance for reproducible local CLI slicing."""
from pathlib import Path
import hashlib
import json

CAD = Path(__file__).resolve().parents[1]
SOURCE = Path('/Applications/BambuStudio.app/Contents/Resources/profiles/BBL')
OUT = CAD / 'prototypes/R29-integrable/slicing/S01-P1S-PLA-04'
provenance = {}


def resolve(kind, name, stack=()):
    if name in stack:
        raise ValueError(f'Preset inheritance cycle: {stack + (name,)}')
    path = SOURCE / kind / (name + '.json')
    raw = path.read_bytes()
    data = json.loads(raw)
    provenance[str(path.relative_to(SOURCE))] = hashlib.sha256(raw).hexdigest()
    result = resolve(kind, data['inherits'], stack + (name,)) if data.get('inherits') else {}
    for include in data.get('include', []):
        result.update(resolve(kind, include, stack + (name,)))
    result.update(data)
    result.pop('inherits', None)
    result.pop('include', None)
    return result


def main():
    machine = resolve('machine', 'Bambu Lab P1S 0.4 nozzle')
    machine['printer_settings_id'] = 'Bambu Lab P1S 0.4 nozzle'
    process = resolve('process', '0.16mm Optimal @BBL X1C')
    filament = resolve('filament', 'Generic PLA')
    # Use conservative trial speeds while keeping the official P1S start/end code.
    overrides = {
        'name': 'AgentDock S01 0.16 PLA trial',
        'print_settings_id': 'AgentDock S01 0.16 PLA trial',
        'wall_generator': 'arachne', 'wall_loops': '4',
        'top_shell_layers': '5', 'bottom_shell_layers': '5',
        'sparse_infill_density': '25%', 'sparse_infill_pattern': 'gyroid',
        'outer_wall_speed': ['40', '40'], 'inner_wall_speed': ['60', '60'],
        'small_perimeter_speed': ['50%', '50%'],
        'sparse_infill_speed': ['80', '80'], 'internal_solid_infill_speed': ['60', '60'],
        'top_surface_speed': ['35', '35'], 'gap_infill_speed': ['35', '35'],
        'initial_layer_speed': ['20', '20'], 'initial_layer_infill_speed': ['30', '30'],
        'bridge_speed': ['25', '25'],
        'default_acceleration': ['2000', '2000'], 'outer_wall_acceleration': ['1000', '1000'],
        'travel_speed': ['300', '300'], 'travel_acceleration': ['5000', '5000'],
        'enable_support': '0', 'support_type': 'normal(auto)', 'support_style': 'default',
        'support_speed': ['50', '50'], 'support_interface_speed': ['30', '30'],
        'bridge_no_support': '1', 'brim_type': 'outer_only', 'brim_width': '3',
        'brim_object_gap': '0.15', 'elefant_foot_compensation': '0.15',
        'enable_prime_tower': '0', 'timelapse_type': '0',
    }
    process.update(overrides)
    filament['filament_max_volumetric_speed'] = ['8']
    filament['filament_colour'] = ['#ED7B24']
    filament['additional_cooling_fan_speed'] = ['0']
    for name, data in [('machine', machine), ('process', process), ('filament', filament)]:
        (OUT/'profiles'/f'{name}.json').write_text(json.dumps(data, indent=2)+'\n')
    supported = dict(process, enable_support='1')
    (OUT/'profiles/process-supported.json').write_text(json.dumps(supported, indent=2)+'\n')
    evidence = {
        'slicer': 'Bambu Studio 2.8.2.61',
        'official_release': 'https://github.com/bambulab/BambuStudio/releases/tag/v02.08.02.61',
        'dmg_sha256': 'cf648a95858fb630e1353c4987038df60d6caab693f18411fb95fb809f2d6926',
        'source_preset_hashes': provenance, 'process_overrides': overrides,
        'filament_overrides': {'filament_max_volumetric_speed': ['8'], 'filament_colour': ['#ED7B24'], 'additional_cooling_fan_speed': ['0']},
        'supported_process_override': {'enable_support': '1'},
        'user_authorized_conditional_profile': 'PLA / 0.4 mm; actual school spool and nozzle unknown',
        'bed_assumption': 'Textured PEI Plate', 'machine_gcode_modified': False,
    }
    (OUT/'evidence/profile-provenance.json').write_text(json.dumps(evidence, indent=2)+'\n')
    print('Resolved official P1S, 0.16 mm process and Generic PLA profiles')


if __name__ == '__main__':
    main()
