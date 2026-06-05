# modeling_exoplanet_orbit.py

import numpy as np
import matplotlib.pyplot as plt
from astropy import constants as const
from astropy import units as u
from scipy.optimize import newton

# Step 1: Physics: modeling an orbit of Exoplanet and calculation it speed of ray
# Step 2: Formula. Coding
const.M_sun
const.M_jup
const.G
period = 3 * u.day
t = np.linspace(1, 3, 100)
a = ((const.G * (const.M_sun + const.M_jup) * period**2) / (4 * np.pi**2)) ** (1 / 3)
K = (2 * np.pi * a * const.M_jup) / (period * (const.M_sun + const.M_jup))

# funstion newton
def f_newton(E, M_val, e):
    return E - e * np.sin(E) - M_val

e = .01
t_sec = t * 24 * 3600
M = (2 * np.pi * t_sec) / period.value
s_newton = np.vectorize(newton, excluded=['e'])
opt = np.array([newton(f_newton, x0=M_val, args=(M_val, e)) for M_val in M])
nu = opt + e * np.sin(opt)
V_r = K * (np.cos(nu) + e)

print(V_r)