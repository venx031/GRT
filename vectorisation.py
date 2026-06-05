# vectorisation.py

import numpy as np

# Constants
G = 6.6743e-11
M = 8.25e36
a = 1.71e14
r_min = 1.8e13
r_max = 3.24e14
r_arr = np.linspace(r_min, r_max, 1000)

# Calculation of array of speeds
v = np.sqrt(G * M * (2 / r_arr - 1 / a))
v_min = np.min(v) / 1000
v_max = np.max(v) / 1000

print(v)
print(v_min) # solution: 422.9563293417114
print(v_max) # solution: 7613.213928150808