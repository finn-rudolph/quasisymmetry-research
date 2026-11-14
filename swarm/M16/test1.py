"""R1 checks: (a) exact seeds solve the stage-L system (mod p and float); (b) Jacobian vs finite differences (float);
(c) syzygy count: rank of the Jacobian at a random point vs #equations - C(L,3)."""
import sys, time
import numpy as np
from vj import Stage, P, rank
from seeds import axisym, transl
import sympy as sp

L = int(sys.argv[1]) if len(sys.argv) > 1 else 6
x, y, z = sp.symbols('x y z')
t0 = time.time()
for p in (P, None):
    S, X = axisym(L, 1, [Fraction_ := 0, 0, 0, 0] if False else ['1/3', '1/2', '-1/5', '1/7'], '3/2', '1/5', p=p)
    F = S.residual(X)
    print(f"axisym seed, p={p}: stage {L}: {S.nunk} unknowns, {S.neq} equations, |F| = {np.abs(F).max()}")
    S2, X2 = transl(L, 2, x**3 - 3 * x * y**2 + x * y, p=p)
    print(f"translation seed, p={p}: |F| = {np.abs(S2.residual(X2)).max()}")
# Jacobian check (float, random point)
S = Stage(L, None)
rng = np.random.default_rng(0)
X = rng.standard_normal(S.nunk) * 0.3
J = S.jacobian(X)
h = 1e-6
Jfd = np.zeros_like(J)
for k in range(S.nunk):
    e = np.zeros(S.nunk); e[k] = h
    Jfd[:, k] = (S.residual(X + e) - S.residual(X - e)) / (2 * h)
print(f"Jacobian vs FD: max diff {np.abs(J - Jfd).max():.2e} (|J| {np.abs(J).max():.2e})")
# exact Jacobian rank at a random point mod p
Sp = Stage(L, P)
Xp = rng.integers(0, P, Sp.nunk)
Jp = Sp.jacobian(Xp)
from math import comb
r = rank(Jp)
print(f"random point mod p: rank J = {r}, #eq = {Sp.neq}, #eq - C(L,3) = {Sp.neq - comb(L, 3)}, #unk = {Sp.nunk}"
      f"  [{time.time() - t0:.1f}s]")
