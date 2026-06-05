# quantum_tunnelling.py

import numpy as np
import sympy as sp

# (SymPy)
m, E, V0, a, h = sp.symbols('m E V0 a h')

# (Math formulas)
kB = sp.sqrt(2 * m * E) / h # wave vector before barrier
kA = sp.sqrt(2 * m * (V0  - E)) / h # wave vector after barrier
T = 1 / (1 + (V0**2) / (4 * E * (V0 - E)) * sp.sinh(kA)**2) # transparancy coeff

E_arr = np.linspace(.01, 10, num=1000)
lmbd = sp.lambdify((V0, m, E, a, h), T, 'numpy')

print(lmbd) # solve: <function _lambdifygenerated at 0x7f27dd6235e0>
print(lmbd(5, 1, E_arr, 1, 1))