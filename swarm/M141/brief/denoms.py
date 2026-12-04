"""M141 brief: primes in the coefficient denominators of the reduced level-<=4 pressure system (reduce_p.py), and in
the numerators' content (bad reduction), to see which small primes the F_p-census may use."""
import sys, io, contextlib
from math import lcm, gcd
from sympy import factorint
sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()):
    import reduce_p as R
for nm in ('KPP', 'T2expr', 'S', 'Cb', 'Xh'):
    p = getattr(R, nm)
    den = 1
    for m, c in p.to_dict().items():
        den = lcm(den, int(c.q))
    print('%s: lcm of denominators = %d = %s' % (nm, den, factorint(den)))
