# quantum_evoparation_mini_black_holes.py

import numpy as np
import sympy as sp
from astropy import constants as const
from astropy import units as u

# (Atropy)
const.G # gravitation
const.c # speed of light
const.hbar # Planck constant
const.k_B # Bolzman constant
M = 1 # mass

# (SymPy)
M = sp.Symbol('M')
G_val = const.G.value
c_val = const.c.value
hbar_val = const.hbar.value
kb_val = const.k_B.value

A = 16 * np.pi * M**2 # area horizon
#P = (const.hbar * const.c**6) / (15360 * np.pi * const.G**2 * M**2).value # radiation power
P_val = (hbar_val * c_val**6) / (15360 * np.pi * G_val**2 * M**2) # radiation power
Th = (hbar_val * c_val) / (8 * np.pi * G_val * M * kb_val) # Hawking temp
energy_arr = np.logspace(1, 5, num=50)

diff_mass = sp.integrate(1 / P_val, M) # diff mass

print(diff_mass) # solve: 9.35903135659732e-34*M**3