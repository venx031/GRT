# red_shift_gravitation_and_time_dilation_about_eventHorizon.py
# Time calculate for austronaut who falling down into Black Hole

import numpy as np
import sympy as sp
from astropy import constants as const
from astropy import units as u

# (Atropy)
const.M_sun
const.G
const.c
M = 4.1e6 * const.M_sun.value

# (SymPy)
r = sp.Symbol('r')
N = sp.Symbol('N')
E0 = 1
G_val = const.G.value
c_val = const.c.value


# (NumPy)
Rs = (2 * G_val * M) / (c_val**2)
r_arr = np.linspace(1.001, 10, num=100) * Rs
dAstro = 1
dEarth = 1 / np.sqrt(1 - Rs / r_arr)
E_inf = np.sqrt(1 - Rs / r_arr)
E_inf_sym = sp.sqrt(1 - Rs / r) - 1 / N
r_analytic = sp.solve(E_inf_sym, r)

print(r_analytic) # solve: [12108325312.011*N**2/(N**2 - 1.0)]
print(r_arr[5]) # solve: 17623606338.473904
