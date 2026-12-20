import math
import unittest

import physics_helper as ph


class PhysicsHelperTests(unittest.TestCase):
    def test_spring_period(self):
        # m = 1 kg, k = 4 * pi^2 N/m gives T = 1 s
        self.assertAlmostEqual(ph.spring_period(1, 4 * math.pi ** 2), 1.0)

    def test_pendulum_period(self):
        # L = g gives T = 2 * pi
        self.assertAlmostEqual(ph.pendulum_period(9.8, 9.8), 2 * math.pi)

    def test_frequency_and_period(self):
        self.assertAlmostEqual(ph.frequency_from_period(0.5), 2.0)
        self.assertAlmostEqual(ph.period_from_frequency(4), 0.25)

    def test_wave_speed(self):
        self.assertAlmostEqual(ph.wave_speed(500, 0.68), 340.0)

    def test_sound_speed_in_air(self):
        self.assertAlmostEqual(ph.sound_speed_in_air(20), 343.0)

    def test_bad_values_raise_error(self):
        with self.assertRaises(ValueError):
            ph.spring_period(-1, 5)
        with self.assertRaises(ValueError):
            ph.wave_speed(0, 2)

    def test_command_line(self):
        self.assertEqual(ph.main(["wave", "500", "0.68"]), 0)
        self.assertEqual(ph.main(["spring", "-1", "5"]), 1)


if __name__ == "__main__":
    unittest.main()
