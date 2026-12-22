import unittest

from MCP_Server.matlab_interface import MatlabInterface


class TestMatlabInterface(unittest.TestCase):

    def test_matlab_session(self):
        matlab = MatlabInterface()

        matlab.start()
        self.assertIsNotNone(matlab.eng)

        # Verify repeated startup does not create another session
        matlab.start()
        self.assertIsNotNone(matlab.eng)

        # Test MATLAB dynamic pressure calculation
        q = matlab.calculate_dynamic_pressure(1.225, 100.0)
        self.assertAlmostEqual(q, 6125.0)

        matlab.stop()
        self.assertIsNone(matlab.eng)


if __name__ == "__main__":
    unittest.main()