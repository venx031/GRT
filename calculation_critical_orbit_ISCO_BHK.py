# calculation_critical_orbit_ISCO_BHK.py

import numpy as np
import astropy.units as u
from astropy.constants import G, c
import matplotlib.pyplot as plt

# Step 1: Physical idea - Calculation critical orbit (ISCO)
# Step 2: Formula search
M = 4.1e6 * u.M_sun # mass from Astropy for Sagittarius A*
a = .99 # rotation parametr for Sagittarius A
scale = (G * M) / (c**2)
Z1 = 1 + (1 - a**2)**(1/3) * ((1 + a)**(1/3) + (1 - a)**(1/3))
Z2 = np.sqrt(3 * a**2 + Z1**2)

# Step 3, 4: Coding, Calculation, Visualisation
R_isco = scale * (3 + Z2 - np.sqrt((3 - Z1) * (3 + Z1 + 2 * Z2)))
R_isco_km = R_isco.to(u.km)

print(R_isco_km) # solve: 8805767.099837884 km

# Let's calculate the alternative radii for comparison (also in km)
R_isco_static = (6 * scale).to(u.km).value
R_horizon_static = (2 * scale).to(u.km).value
R_isco_kerr_value = R_isco_km.value  # We take just the number from your variable

# Configuring the graph (top view)
fig, ax = plt.subplots(figsize=(8, 8))

# Drawing orbits as circles
circle_horizon = plt.Circle((0, 0), R_horizon_static, color='black', label='Event horizon (Schwarzschild)')
circle_kerr = plt.Circle((0, 0), R_isco_kerr_value, color='red', fill=False, linewidth=2, linestyle='--', label='ISCO (Kerr, a=0.99)')
circle_static = plt.Circle((0, 0), R_isco_static, color='blue', fill=False, linewidth=2, label='ISCO (Schwarzschild, a=0)')

# Add to the chart
ax.add_patch(circle_horizon)
ax.add_patch(circle_kerr)
ax.add_patch(circle_static)

# Design
limit = R_isco_static * 1.2
ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)
ax.set_aspect('equal')
ax.set_title("Comparison of Inertial Suborbital Circles (ISCOs) for Sagittarius A*", fontsize=12)
ax.set_xlabel("Distance (km)")
ax.set_ylabel("Distance (km)")
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend()

plt.show()