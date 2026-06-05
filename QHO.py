# QHO.py
# Modeling quantum harmonical oscilator

import numpy as np
import sympy as sp

# (SymPy)
xi, x0 = sp.symbols('xi x0')
psi1_sym = (1 / sp.pi * x0**2)**(1/4) * sp.sqrt(2) * xi * sp.exp(-xi**2 / 2) # wave func
Pn = psi1_sym**2

# (NumPy)
h, m, w = 1, 1, 1 # constants
netVal_arr = np.linspace(-5, 5, num=100) # values array
sl = np.sqrt(h / (m * w)) # scale lenght
psi0 = (1 / np.pi * sl**2)**(1/4) * np.exp(-netVal_arr**2 / 2) # wave func
psi1 = (1 / np.pi * sl**2)**(1/4) * np.sqrt(2) * netVal_arr * np.exp(-netVal_arr**2 / 2) # wave func
probe0 = psi0**2 # probe
probe1 = psi1**2 # probe
integral0 = np.trapezoid(probe0, netVal_arr)
integral1 = np.trapezoid(probe1, netVal_arr)

print(integral0, integral1) # solve: 0.9999999999983314 0.9999999999138044
#print(Pn) # solve: 2*xi**2*(x0**2)**0.5*exp(-xi**2)/pi**0.5