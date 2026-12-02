import math

class SecondOrderTransient:
    def __init__(self, omega_n, zetta):
        self.omega_n = omega_n
        self.zetta   = zetta

    def damping_factor(self):
        # alpha = zetta * omega_n
        self.alpha = self.zetta * self.omega_n
        return f"The damping factor is {self.alpha}."

    def damped_frequency_oscillation(self):
        self.omega_d = self.omega_n * math.sqrt(1 - self.zetta ** 2)
        return f"The damped frequency of oscillation is {self.omega_d}."
    
    def rise_time(self, theta, omega_d):
        # Tr = npi / theta
        self.tr = math.pi - theta / omega_d
        return f"The rise time of system is {self.tr}."
    
    def peak_time (self, omega_d):
        # Tp = pi / wd
        self.tp = math.pi / omega_d
        return f"The peak time of the system is {self.tp}."
    
    def settling_time(self):
        # Note that this is based on  2 % error
        # Ts = 4 / zetta * wn
        self.ts = 4 / (self.zetta * self.omega_n) 
        return f"The settling time of the system is {self.ts}"
    



