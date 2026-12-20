"""M278. Cross-check with the third-order list (M277 components.md, entry x31; fact 1c5c866f).

X31's hypersurface for a conic of rate om on the particular branch at third order:
  H(n, om, A, J) = (A^2-1)(A F + G) - 3 A om + 8 J,
  F = 4 (2n-om)(J^2+(n-om)^2)(3J^2+6n^2-8n om+3om^2),
  G = -8 om (2n-om) J (J^2+(n-om)^2) + 4 (3n-om) J^2 - 2 (20n^3-43n^2 om+32 n om^2-8 om^3).
A cubic-first jet is particular through level 3, so its level-3 constraint on the conic must be H = 0 with
om = W, n = lambda W, J = I2 - (n - om) A = W v.  Compare with engine 1 (exact):
  lambda = 2:   F_s  (the Q3[-2,0] constraint of conic_solve.py)
  lambda = 4/3: the Q3[-2,0] generator of conic_solve43.py
"""
import sys
sys.path.insert(0, "swarm/M278/review/rerun")
import sympy as s
from flint import fmpq
import conic_shear as CS
import conic_solve as CSV

A, v, W = s.symbols('A v W')


def H(n, om, J):
    F = 4*(2*n - om)*(J**2 + (n - om)**2)*(3*J**2 + 6*n**2 - 8*n*om + 3*om**2)
    G = -8*om*(2*n - om)*J*(J**2 + (n - om)**2) + 4*(3*n - om)*J**2 - 2*(20*n**3 - 43*n**2*om + 32*n*om**2 - 8*om**3)
    return (A**2 - 1)*(A*F + G) - 3*A*om + 8*J


for lam in (s.Integer(2), s.Rational(4, 3)):
    f = CS.build(fmpq(int(lam.p), int(lam.q)), [1] if lam == 2 else [3])
    f.pivot(('Q2', -2, 0), 'j2')
    e = CSV.expr(f, f.eqs[('Q3', -2, 0)], lam)
    assert not (e.free_symbols - {A, v, W}), e.free_symbols
    ratio = s.cancel(s.together(e)/H(lam*W, W, W*v))
    print(f'lambda = {lam}: Q3[-2,0] / H(n = lambda W, om = W, J = W v) = {s.factor(ratio)}')
    assert not (ratio.free_symbols - {A, W}) and ratio != 0
print('PASS: the level-3 constraint of the cubic-first conic solutions is X31\'s hypersurface H = 0 (1c5c866f)')
