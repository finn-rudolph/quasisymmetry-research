"""calibration: next-stage conditions at EXACT symmetric seeds (float): axisymmetric and translation-invariant.
They must vanish (c = 0); rank of their differential along T Z_L shows how the symmetric locus is cut."""
import numpy as np, sympy as sp
from seeds import axisym, transl
from nexttest import next_conditions
for L in (8, 9):
    S, X = axisym(L, 1, ['1/3', '1/2', '-1/5', '1/7'], '3/2', '1/5', p=None)
    np.save(f"swarm/M16/runs/axi_seed_L{L}.npy", X)
    print(f"axisymmetric seed, stage {L}:"); next_conditions(L, X)
x, y, z = sp.symbols('x y z')
S, X = transl(9, 2, x**3 - 3 * x * y**2 + x * y + sp.Rational(1, 3) * (x**4 - 6 * x**2 * y**2 + y**4), p=None)
print("translation seed, stage 9:"); next_conditions(9, X)
