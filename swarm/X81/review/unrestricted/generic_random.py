"""Referee check (X81 generic_ed.md): the two boundary functionals (pure-pressure point at weighted infinity and its
tangent) must kill every residual row identically in the parameters. Test at random rational parameters mod p and
over Q, and redo the Macaulay rank at each random point."""
import sys
from fractions import Fraction as Q
from random import Random
sys.path.insert(0, 'swarm/X81')
from real_exponent import build, macaulay
p = 40009
rng = Random(81)
def residue(z): return int(z.numerator)*pow(int(z.denominator), -1, p) % p
for trial in range(6):
    while True:
        ell, b = Q(rng.randint(1, 40), rng.randint(1, 9)), Q(rng.randint(-9, 9), rng.randint(1, 9))
        if ell > b*b: break
    g = Q(rng.randint(1, 30), rng.randint(1, 7))
    L = Q(rng.randint(-20, 20), rng.randint(1, 7)) if trial % 3 else Q(0)
    w, u = Q(rng.randint(-20, 20), rng.randint(1, 7)), Q(1)
    nm, wt, rows = build(10, p, ell, b, g, L, w, u=u)
    aq = u*(ell-1)+2*w*b; H = u*w/(u*u+w*w); dh, ds = aq, 4*H
    if nm[-1] == 'h4': ds = Q(0)
    ok = True
    for m, f in rows:
        j = m-2; dd = f.to_dict()
        if dd.get((0, j, 0), 0): ok = False
        if (residue(dh)*int(dd.get((1, j-1, 0), 0)) + residue(ds)*int(dd.get((0, j-2, 1), 0))) % p: ok = False
    print('point', tuple(map(str, (ell, b, g, L, w))), 'free', nm, 'functionals kill rows:', ok, flush=True)
    unit = macaulay(rows, wt, p, 9, defect=2)
    print('   generic unit certificate at this point:', unit, flush=True)
# over Q at one random point, through m = 9 (as in exponent_tangent.py)
nm, wt, rows = build(9, 0, Q(7, 3), Q(1, 2), Q(5, 3), Q(-3, 4), Q(2, 5), u=1)
aq = (Q(7, 3)-1)+2*Q(2, 5)*Q(1, 2); H = Q(2, 5)/(1+Q(4, 25))
okq = all(not f.to_dict().get((0, m-2, 0), 0) and
          aq*Q(str(f.to_dict().get((1, m-3, 0), 0))) + 4*H*Q(str(f.to_dict().get((0, m-4, 1), 0))) == 0
          for m, f in rows)
print('over Q at (7/3,1/2,5/3,-3/4,2/5), rows through m=9: functionals kill rows:', okq)
print('DONE')
