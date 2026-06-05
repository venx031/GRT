# calculate_schwarzshield_evoparation_Hawcking.py

import numpy as np
import sympy as sp
from astropy import constants as const
from astropy import units as u

# (Astropy)
const.G # gravitaion
const.hbar # Planck constant
M = 1 # mass
const.c # speed of light
const.k_B # Bolzman constant
const.M_sun # Sun mass
const.M_earth # Earth mass

# (SymPy)
M, G, c, hbar = sp.symbols('M, G, c, hbar')

# (NumPy)
mass_arr = np.logspace(15, 30, num=50)

# (Formulas)
Rs = (2 * const.G * mass_arr) / c**2 # Schwarzshild radius
TH = (const.hbar * c**3) / (8 * np.pi * const.G * mass_arr * const.k_B) # Hawking evap
t_evap = (5120 * np.pi * const.G**2 * mass_arr**3) / (const.hbar * const.c**4)
TH_evap = (5120 * sp.pi * G**2 * M**3) / (hbar * c**4) # Hawkink evap with sp
diff_mass = sp.diff(TH_evap, M) # diff mass

# Black Hole -> Earth
earth = const.M_earth.value
Rs_earth = (2 * const.G.value * earth) / const.c.value**2
t_evap_earth = (5120 * np.pi * const.G.value**2 * earth**3) / (const.hbar.value * const.c.value**4)

print(diff_mass) # solve: 15360*pi*G**2*M**2/(c**4*hbar)
print(Rs_earth) # solve: 0.008870055148059894
print(t_evap_earth) # solve: 1.7917125173011983e+58