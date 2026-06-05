# quantum_researcher_pendulum.py
# Modeling an one-dimensional space oscilator (quantum model of fluctuations into interstellar field)

import numpy as np
import sympy as sp

# Block 1
# (SymPy)
x = sp.Symbol('x') # symbol variable
psi_0 = (1 / sp.pi**(1/4)) * sp.exp(-x**2 / 2) # basic state
psi_1 = (sp.sqrt(2) / sp.pi**(1/4)) * x * sp.exp(-x**2 / 2) # first excitation state
P_0 = psi_0**2 # prob dimension 1
P_1 = psi_1**2 # prob dimension 2
lmbd_P0 = sp.lambdify((x), P_0, 'numpy')
lmbd_P1 = sp.lambdify((x), P_1, 'numpy')

# (NumPy)
point_arr = np.linspace(-4, 4, num=500)
num_x = lmbd_P0(point_arr)
num_y = lmbd_P1(point_arr)