# about_radiation.py

import numpy as np
from astropy import constants as const
from astropy import units as u

# interaction with relict radiation
const.k_B
const.h
T = 2.73 * u.K
B = 57.9 * u.GHz
B_energy = B * const.h
J_arr = np.arange(11)

Ej = (B_energy * J_arr * (J_arr + 1)) # rotation levels energy
gj = 2 * J_arr + 1 # statiс weights
Z = np.sum(gj * np.exp(-Ej / (const.k_B * T))) # static sum
Pj = (gj * np.exp(-Ej / (const.k_B * T)) / Z) # Bolzmann
pop = np.argmax(Pj) # most population
check = np.sum(Pj) # check sum

print(check) # 1.0
print(pop) # 0