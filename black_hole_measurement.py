# black hole_measurement.py

import numpy as np
from astropy import constants as const
from astropy import units as u

# Step 1. Pgusical idea: definition Sgr A* mass
# Step 2. Math model
T = 16.051 * u.yr
a = 5.55e-3 * u.pc

# Step 3. Codeing
M = (4 * np.pi**2 * a**3) / (const.G * T**2)

print(M.to_value(u.M_sun)) # solution: 5823265.134434126