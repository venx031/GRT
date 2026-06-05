# calculation_event_horizon.py

import numpy as np
import astropy.units as u
from astropy import constants as const
import matplotlib.pyplot as plt

# Step 1. Physical idea: It shoud understand,
# which size will be a border for differents black holes with different mass.
# Step 2. Formula search
const.G
const.c
const.M_sun
Rs = 2 * (const.G * const.M_sun) / (const.c**2)

# Step 3. Coding and calculation
M = np.linspace(.1, 10, 50)

def f_mass(M):
    radius = Rs * M

    return radius.to(u.km)

call_f = f_mass(M)
print(call_f) # solve: [ 0.29532501  0.89200206  1.48867912  2.08535618  2.68203323  3.27871029
#                        3.87538734  4.4720644   5.06874146  5.66541851  6.26209557  6.85877263
#                        7.45544968  8.05212674  8.64880379  9.24548085  9.84215791 10.43883496
#                        11.03551202 11.63218908 12.22886613 12.82554319 13.42222024 14.0188973
#                        14.61557436 15.21225141 15.80892847 16.40560552 17.00228258 17.59895964
#                        18.19563669 18.79231375 19.38899081 19.98566786 20.58234492 21.17902197
#                        21.77569903 22.37237609 22.96905314 23.5657302  24.16240726 24.75908431
#                        25.35576137 25.95243842 26.54911548 27.14579254 27.74246959 28.33914665
#                        28.9358237  29.53250076] km

# Step 4. Visualisation and analusis
import matplotlib.pyplot as plt

plt.plot(M, call_f.value) # .value убирает единицы измерения км для графика
plt.xlabel('Mass (Solar Masses)')
plt.ylabel('Radius (km)')
plt.grid(True)
plt.show()