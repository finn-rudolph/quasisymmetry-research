"""Formal series of the meridian label f(s, z), s = t - 1, solving
4 (1+s) (f^2)_ss + (f^2)_zz = 16 (1+s) f,  f = s^2/4 + z^2 + O_3.
Exact rational arithmetic (sympy). Prints the homogeneous parts degree by degree."""
import sys
import sympy as sp

s, z = sp.symbols('s z')
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
f = s**2/4 + z**2
for n in range(3, N + 1):
    cs = sp.symbols(f'c0:{n+1}')
    fn = sum(cs[i] * s**(n - i) * z**i for i in range(n + 1))
    F = f + fn
    E = sp.expand(4*(1+s)*sp.diff(F**2, s, 2) + sp.diff(F**2, z, 2) - 16*(1+s)*F)
    P = sp.Poly(E, s, z)
    eqs = [c for (m, c) in P.terms() if sum(m) == n]
    sol = sp.solve(eqs, cs, dict=True)
    assert len(sol) == 1
    fn = fn.subs(sol[0])
    f = sp.expand(f + fn)
    print(n, sp.factor(fn))
F = f
E = sp.expand(4*(1+s)*sp.diff(F**2, s, 2) + sp.diff(F**2, z, 2) - 16*(1+s)*F)
low = [m for (m, c) in sp.Poly(E, s, z).terms() if sum(m) <= N]
print("residual low-degree terms:", low)
