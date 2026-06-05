# quantum_well_solvers.py
# one-dimensional stationary Schroedinger equation

import numpy as np
import sympy as sp
from sympy.physics.units import hbar, electron_rest_mass, nm

# (SymPy)
n, x, L, m, h = sp.symbols('n x L m h')

# Equations
E = (n**2 * sp.pi**2 * h**2) / (2 * m * L**2) # energy levels
psi = sp.sqrt(2 / L) * sp.sin((n * sp.pi * x) / L) # wave func

# (NumPy)
m_e_val = float(electron_rest_mass.evalf().as_coeff_Mul()[0])
hbar_val = float(hbar.evalf().as_coeff_Mul()[0])
L_val = float(nm.evalf().as_coeff_Mul()[0])
n_state = 2

point_arr = np.linspace(0, L_val, num=100) # points array

psi_num = sp.lambdify([n, x, L, m, h], psi, 'numpy')

psi_val = psi_num(n_state, point_arr, L_val, m_e_val, hbar_val)
Pn = np.abs(psi_val)**2 # probe

print(psi_val)
print(Pn)