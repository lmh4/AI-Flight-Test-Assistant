import unittest
import pandas as pd
from MCP_Server.unit_conversion import unit_conversion

class TestUnitConversions(unittest.TestCase):
    def test_conversions(self):
         
        # 1. make the table (same as your __main__ block)
        # 2. make the units dictionary
        # 3. call the function, saving BOTH results
        test_data = pd.DataFrame({"H": [1000.0], "TAS": [100.0], "MC": [0.5], "P": [1013.25], "T": [273.15]})
        test_units = {"H": "m", "TAS": "m/s", "MC": "Ma", "P": "hPa", "T": "K"}
        new_data, new_units = unit_conversion(test_data,test_units)
        # 4. check one converted value
        self.assertAlmostEqual(new_data["H"][0], 3280.84, places=2)
        self.assertAlmostEqual(new_data["TAS"][0], 328.08, places=2)
        self.assertAlmostEqual(new_data["P"][0], 2116.21, places=2)
        self.assertAlmostEqual(new_data["T"][0], 32, places=2)
        # 5. check one new unit label
        self.assertEqual(new_units["H"], "ft")
        self.assertEqual(new_units["TAS"], "ft/s")
        self.assertEqual(new_units["P"], "lb/ft^2")
        self.assertEqual(new_units["T"], "degF")
        # 6. check the original table is unchanged
        self.assertEqual(test_data["H"][0], 1000.0)
        self.assertEqual(test_data["TAS"][0], 100.0)
        self.assertEqual(test_data["MC"][0], 0.5)
        self.assertEqual(test_data["P"][0], 1013.25)
        self.assertEqual(test_data["T"][0], 273.15)



if __name__ == "__main__":
    unittest.main()
        