# Schwarzshild_metric_tensor.py
# Geometry around Black Hole

import numpy as np
import sympy as sp

# (SymPy)
r, theta, Rs = sp.symbols('r, theta, Rs')
M = sp.Matrix([[-(1 - Rs / r), 0, 0, 0], 
               [0, 1 / (1 - Rs / r), 0, 0],
               [0, 0, r**2, 0],
               [0, 0, 0, r**2 * sp.sin(theta)**2]
               ])
M_det = M.det()
M_inv = M.inv()

#print(M_det) # r**4*(Rs/r - 1)*sin(theta)**2/(-Rs/r + 1)
#print(M_inv) # Matrix([[-r/(-Rs + r), 0, 0, 0], [0, (-Rs + r)/r, 0, 0], [0, 0, r**(-2), 0], [0, 0, 0, 1/(r**2*sin(theta)**2)]])
print(sp.simplify(M_det)) # -r**4*sin(theta)**2