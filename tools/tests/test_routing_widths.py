import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from routing_widths import audit


class RoutingWidths(unittest.TestCase):
    def setUp(self):
        self.policy = dict(power_nets=['5V', '3V3', 'GND'], mcu_supply_nets=['3V3', 'GND'],
                           signal_width_mm=.25, power_width_mm=1., mcu_supply_width_mm=.5,
                           mcu_supply_region_mm=[0, 0, 10, 10], exceptions=[])

    def track(self, net='DATA', width=.25, end=(2, 1)):
        return dict(uuid='track', net=net, width_mm=width, start_mm=[1, 1], end_mm=list(end), length_mm=1.)

    def test_narrow_power_and_old_signal_width_are_rejected(self):
        for track in [self.track('5V', .25), self.track('DATA', .2), self.track('3V3', .5, (20, 1))]:
            self.assertFalse(audit([track], self.policy)['passed'])
        for track in [self.track(), self.track('5V', 1.), self.track('3V3', .5)]:
            self.assertTrue(audit([track], self.policy)['passed'])

    def test_escape_is_bound_to_exact_geometry_and_net(self):
        track = self.track('5V', .5)
        self.policy['exceptions'] = [dict(track, max_length_mm=1.001, reason='pad escape')]
        self.assertTrue(audit([track], self.policy)['passed'])
        for field, value in [('net', '3V3'), ('width_mm', .25), ('end_mm', [3, 1]), ('length_mm', 2.)]:
            changed = copy.deepcopy(track)
            changed[field] = value
            self.assertFalse(audit([changed], self.policy)['passed'])
        self.assertFalse(audit([], self.policy)['passed'])


if __name__ == '__main__':
    unittest.main()
