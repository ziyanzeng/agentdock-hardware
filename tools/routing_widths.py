"""Audit real copper, including tightly bounded package escape exceptions."""
from collections import Counter
from math import isclose


def audit(tracks, policy):
    exceptions = {e['uuid']: e for e in policy['exceptions']}
    used, violations, counts = set(), [], Counter()
    if len(exceptions) != len(policy['exceptions']):
        violations.append({'reason': 'duplicate exception UUID'})
    region = policy['mcu_supply_region_mm']

    def near(a, b):
        return len(a) == len(b) and all(isclose(x, y, abs_tol=1e-5) for x, y in zip(a, b))

    for t in tracks:
        counts[str(t['width_mm'])] += 1
        e = exceptions.get(t['uuid'])
        if e:
            used.add(t['uuid'])
            endpoints_match = ((near(t['start_mm'], e['start_mm']) and near(t['end_mm'], e['end_mm'])) or
                               (near(t['start_mm'], e['end_mm']) and near(t['end_mm'], e['start_mm'])))
            if (t['net'] != e['net'] or not isclose(t['width_mm'], e['width_mm'], abs_tol=1e-6)
                    or not endpoints_match or t['length_mm'] > e['max_length_mm'] + 1e-6
                    or not e.get('reason')):
                violations.append(dict(t, reason='escape differs from documented net, geometry, width or length'))
            continue
        power = t['net'] in policy['power_nets']
        local = t['net'] in policy['mcu_supply_nets'] and all(
            region[0] <= p[0] <= region[2] and region[1] <= p[1] <= region[3]
            for p in (t['start_mm'], t['end_mm']))
        allowed = [policy['power_width_mm']] if power else [policy['signal_width_mm']]
        if local:
            allowed.append(policy['mcu_supply_width_mm'])
        if not any(isclose(t['width_mm'], width, abs_tol=1e-6) for width in allowed):
            violations.append(dict(t, reason='width outside routing policy', allowed_mm=allowed))
    for uuid in sorted(set(exceptions) - used):
        violations.append({'uuid': uuid, 'reason': 'documented escape no longer exists; review policy'})
    return dict(passed=not violations, track_width_counts= dict(sorted(counts.items())),
                documented_escapes=len(used), violations=violations)
