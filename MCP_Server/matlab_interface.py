import matlab.engine
import os

class MatlabInterface:
    def __init__(self):
        self.eng = None

    def start(self):
        if self.eng is None:
            self.eng = matlab.engine.start_matlab()

            matlab_path = os.path.abspath(
                r"C:\Users\logan\Aerospace_Projects\AI_Flight_Test_Assistant\MATLAB"
            )
            
            self.eng.addpath(
            self.eng.genpath(matlab_path),
            nargout=0
            )
            
            print("MATLAB session started")

    def calculate_dynamic_pressure(self,density,velocity):
            if self.eng is None:
                 raise RuntimeError("Matlab is not running")
            q = self.eng.calculate_dynamic_pressure(density, velocity)

            return q

            
    def stop(self):
        if self.eng is not None:
            self.eng.quit()
            self.eng = None
            print("MATLAB session closed")
