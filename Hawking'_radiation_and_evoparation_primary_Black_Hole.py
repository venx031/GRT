# Hawking'_radiation_and_evoparation_primary_Black_Hole.py
# Writing the module for analytic conclusion equations of evolution PBH and they next numerical modeling

import numpy as np
import sympy as sp

# (SymPy)
G, c, h, M, t, tau, M0 = sp.symbols('G c h M t tau M0') # symbols for the constant, mass and temp
T = (h * c**3) / (8 * sp.pi * G * M) # Hawking' temp
a = (h * c**4) / (15360 * sp.pi * G**2)
d = -(a / M**2)
inter0 = sp.integrate(M**2, (M, M0, 0))
inter1 = sp.integrate(a, (t, 0, tau))
equel = sp.Eq(inter0, inter1)
svl = sp.solve(equel, tau)

# (NumPy)
t_arr = np.linspace(0, tau, num=1000)
lmbd = sp.lambdify((M0, G, c, h), svl[0], 'numpy')

print(equel) # solve: Eq(-M0**3/3, c**4*h*tau/(15360*pi*G**2))
print(svl) # solve: [-5120*pi*G**2*M0**3/(c**4*h)]
print(lmbd) # solve: <function _lambdifygenerated at 0x7f1629679a60>