import unittest

from MCP_Server.flight_parameters import (
    calculate_dynamic_pressure,
    calculate_Mach
)

class TestFlightParameters(unittest.TestCase):
    def test_dynamic_pressure(self):
        result = calculate_dynamic_pressure(1.225, 100)
        self.assertAlmostEqual(result, 6125.0)
        with self.assertRaises(ValueError):
            calculate_dynamic_pressure(-1,240)
        with self.assertRaises(ValueError):
            calculate_dynamic_pressure(1,-200)
        result = calculate_dynamic_pressure(1.225, 0)
        self.assertAlmostEqual(result,0)
    def test_mach(self):
        result = calculate_Mach(240, 340)
        self.assertAlmostEqual(result, 0.70588,places=5)
        with self.assertRaises(ValueError):
            calculate_Mach(-1,1)
        with self.assertRaises(ValueError):
            calculate_Mach(1,-1)
        with self.assertRaises(ValueError):
            calculate_Mach(240,-340)
        with self.assertRaises(ValueError):
            calculate_Mach(240, 0)
        result = calculate_Mach(0,340)
        self.assertAlmostEqual(result,0)

if __name__ == "__main__":
    unittest.main()
