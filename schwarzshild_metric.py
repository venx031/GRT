# schwarzshild_metric.py

import numpy as np

# Constants
c = 1 # speed of light
G = 1 # gravitation
r = np.linspace(2.1, 10, 100)
theta = np.pi / 2
M = 1 # mass

def schwarzshild_metric(r, theta, M=1):
    g = np.zeros((len(r), 4, 4))
    rs = 2 * M
    g[:,0,0] = -(- 1 - rs / r)
    g[:,1,1] = (1 - rs / r)
    g[:,2,2] = r * r
    g[:,3,3] = ((r * r) * np.sin(theta)**2)

    return g

call_f = schwarzshild_metric(r, theta, M=1)
print(call_f) # [[1.20000000e+00 0.00000000e+00 0.00000000e+00 0.00000000e+00]
#                [0.00000000e+00 8.00000000e-01 0.00000000e+00 0.00000000e+00]
#                [0.00000000e+00 0.00000000e+00 1.00000000e+02 0.00000000e+00]
#                [0.00000000e+00 0.00000000e+00 0.00000000e+00 1.00000000e+02]]]