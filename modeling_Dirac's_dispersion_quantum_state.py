# Modeling_Dirac's_scattered_quantum_state_on_the_Black_Hole_rotate.py

import numpy as np
from astropy import constants as const
from astropy import units as u

# We shoud coding a calculation of amplitude it the scattered wave
# Numpy and Astropy
const.G
const.c
const.M_sun

M_phys = 4.1e6 * const.M_sun
M_geom = (const.G * M_phys) / (const.c**2)
M = M_geom.to(u.m).value

r = 1.01
r0 = 50
mu = .1 / M
sigma = .2 / M
m = 1
a = .9 * M

r_plus = (M + np.sqrt(M**2 - a**2))
r_mul = r * r_plus
r0_mul = r0 * M
r_arr = np.linspace(r_mul, r0_mul, 1000)
L = 2.0
D = ((r_arr**2 - 2 * M * r_arr) + (a**2))

sigma_eff = ((sigma - (a * m) / (2 * M * r_plus))**2 - (D / r_arr**2) * (mu**2 + (L / r_arr**2)))

print(sigma_eff[0], sigma_eff[1]) # solution: 1.9220776928457844e-22 -2.925834557217907e-22