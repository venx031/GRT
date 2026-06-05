# modeling_photon_orbit_about_event_horizon.py
# In this task I'm researching behavior photon about a black hole

import numpy as np
import sympy as sp
from astropy import constants as const
from astropy import units as u

# (SymPy)
r, M, gamma = sp.symbols('r M gamma')
A = (1 - 2 * M / r) + (gamma * M**2 / r**2)
Veff = A / r**2

# (Astropy)
MSun = 4e6 * const.M_sun.value
G_val = const.G.value
c_val = const.c.value
Mm = const.G * MSun / const.c**2
Mm_val = (G_val * MSun) / (c_val**2)
gamma_val = .1

# (NumPy)
Rs = (2 * G_val * MSun) / (c_val**2) # Schwarzschild radius
rad_arr = np.linspace(1.5, 10, 10) * Rs
A_num = (1 - 2 * Mm_val / rad_arr) + (gamma_val * Mm_val**2 / rad_arr**2)
potential = A_num / rad_arr**2
Veff.diff(r)

print(potential) # solve: [1.09702427e-21 7.13680861e-22 4.41207203e-22 2.94064796e-22
#                          2.08749346e-22 1.55464908e-22 1.20122408e-22 9.55353676e-23
#                          7.77639982e-23 6.45123259e-23]

print(Veff.diff(r)) # solve: (-2*M**2*gamma/r**3 + 2*M/r**2)/r**2 - 2*(M**2*gamma/r**2 - 2*M/r + 1)/r**3