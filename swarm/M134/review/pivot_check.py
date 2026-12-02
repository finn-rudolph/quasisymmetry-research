"""Referee of M134: the pivot of q_n at every even level n >= 4 is 2 n i K (hand derivation in REVIEW.md, verdict 4).

M35's engines assert only that the q_n coefficient in Qn_(m, m-1) is (constant) * i K: pline symbolically at the levels
it is run (8 K at n = 4, 12 K at n = 6; level 8 on the cluster, CART8), pcross at the parameters of each run. This
script records the constant at n = 4..10 in M35's pointwise engine (pcross, over Q) at a crossing with RANDOM rational
values of the five parameters AND of all unknowns (a_n, s_n, nr_n, ni_n, p_n, l_n), so that nothing is special.
Expected: 8, 12, 16, 20 (= 2 n), real part 0 (asserted by the engine).
Run: swarm/sw run M134 swarm/M134/review/pivot_check.py [L] [seed]   (L = 11 reaches level 10)."""
import sys, os, random, time
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M35'))
import pcross

L = int(sys.argv[1]) if len(sys.argv) > 1 else 11
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = random.Random(seed)
rnd = lambda: Fraction(rng.randint(-9, 9), rng.randint(1, 7))

found = []
Base = pcross.SerBase


class NumBase(Base):
    """SerBase whose 'unknowns' are random rational numbers (the engine then runs on numbers only)"""

    def __init__(self, names, p=None, prec=10):
        super().__init__(names, p=p, prec=prec)
        self.gen = {n: self.num(rnd()) for n in self.names}

    def ratio(self, f, g):
        c = super().ratio(f, g)
        found.append(c)
        return c


pcross.SerBase = NumBase
par = dict(h0=rnd(), g0=rnd() or Fraction(3), s0=rnd(), p0=rnd() or Fraction(1, 2), l0=rnd())
t0 = time.time()
SB, LS, info = pcross.crossing(L, par, p=None, verbose=False)
levels = list(range(4, (L - 1 if (L - 1) % 2 == 0 else L - 2) + 1, 2))
print('seed', seed, 'stage', L, 'parameters', {k: str(v) for k, v in par.items()}, '(%.1f s)' % (time.time() - t0))
ok = len(found) == len(levels)
for n, c in zip(levels, found):
    good = c == 2 * n
    ok &= good
    print('level %2d: coefficient of q_n in Im Qn_(%d,%d) = %s * K   (2n = %d) %s' % (n, n // 2, n // 2 - 1, c, 2 * n,
                                                                              'OK' if good else 'FAIL'))
print('PIVOT 2 n K:', 'ALL OK' if ok else 'FAILED')
raise SystemExit(0 if ok else 3)
