# Relative_doppler_shift_of_temp.py
# Tallman' effect - than closer more warmth

import numpy as np
import sympy as sp
from astropy import constants as const
from astropy import units as u

# (Astropy)
const.G
const.c
const.hbar
const.k_B
M = 10 * const.M_sun.value

# (Astropy to value)
G_val = const.G.value
c_val = const.c.value
hbar_val = const.hbar.value
kb_val = const.k_B.value

Rs = (2 * G_val * M) / (c_val**2) # Schwarzschild radius
Th = (hbar_val * c_val**3) / (8 * np.pi * G_val * M * kb_val) # Hawking temp

# (SymPy)
r, T_loc = sp.symbols('r T_loc')
eq = T_loc - Th / sp.sqrt(1 - Rs / r)

# (NumPy)
r_arr = np.linspace(1.0001, 2, num=50) * Rs
T_loc_arr = Th / np.sqrt(1 - Rs / r_arr)

r_analytic = sp.solve(eq, r)

print(r_analytic) # solve: [7.38312519025062e+49*T_loc**2/(2.5e+45*T_loc**2 - 9.51802838478043e+28)]