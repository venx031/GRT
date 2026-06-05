# one_sphere_quantum_potential.py
# Modeling wave function (MWF)

import numpy as np
import sympy as sp

# (SymPy)
x, n, L = sp.symbols('x n L') # symbols variables
psi = sp.sqrt(2 / L) * sp.sin((n * sp.pi * x) / L) # wave function
Pn = psi**2 # probe

# (NumPy)
psi_sym = sp.lambdify((x, n, L), psi, 'numpy')
Pn_sym = sp.lambdify((x, n, L), Pn, 'numpy')

n_sym = 3.0
L_sym = 1.0
point_arr = np.linspace(0, L_sym, num=100) # points array

psi_vals = psi_sym(point_arr, n_sym, L_sym)
P_vals = Pn_sym(point_arr, n_sym, L_sym)

print(psi_vals)
print(P_vals)