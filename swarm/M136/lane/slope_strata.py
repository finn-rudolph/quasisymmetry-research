"""M136: the strata are the orders of stationarity of the slope a = g/K at the symmetry point, in the machinery of
the strata themselves (build_l5.py: D^k a for k = 1..4 at Fix, dump 'afix'; substitutions of stratum.py):
on S_j (KC1 = .. = KC_(j-1) = 0 imposed by substitution), D^j a at Fix = KC_j * (a unit), and D^k a = 0 for k < j.
Usage: slope_strata.py DUMP (build_l5.py --top --dump, mod p)"""
import pickle, sys
from flint import nmod_mpoly_ctx
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p); G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
KC = [ctx.from_dict(f) for f in dd['KC']]
A = {k: ctx.from_dict(v[0]) for k, v in dd['afix'].items()}


def strip(f):
    d = f.to_dict()
    if not d:
        return f
    m0 = [min(e[i] for e in d) for i in range(2)]
    return ctx.from_dict({(e[0] - m0[0], e[1] - m0[1]) + e[2:]: c for e, c in d.items()})


def is_unit(f):
    return len(f) == 1 and all(x == 0 for x in f.degrees()[2:])


def sub(f, var, num, den):
    jv = ix[var]; D_ = f.degrees()[jv]
    return sum((ctx.from_dict({tuple(0 if t == jv else x for t, x in enumerate(e)): c}) * num ** e[jv] * den ** (D_ - e[jv])
                for e, c in f.to_dict().items()), ctx.constant(0))


ok = True
for J in range(1, 5):
    A_ = dict(A); KC_ = list(KC)
    for i, var in enumerate(('hF', 'rho', 'hFF')[:J - 1]):
        kc = strip(KC_[i]); jv = ix[var]; cf = kc.derivative(jv)
        assert kc.degrees()[jv] == 1 and is_unit(cf)
        num, den = -(kc - cf * G[jv]), cf
        A_ = {k: sub(f, var, num, den) for k, f in A_.items()}
        KC_ = [sub(f, var, num, den) for f in KC_]
    low = [k for k in range(1, J) if not A_[k].is_zero()]
    q, r = divmod(strip(A_[J]), strip(KC_[J - 1]))
    good = not low and r.is_zero() and is_unit(q)
    ok &= good
    print('S%d: D^k a = 0 at Fix for k < %d: %s; D^%d a = KC%d * (%s): %s' % (J, J, not low, J, J, q if r.is_zero() else '-', good))
print('ALL OK' if ok else 'FAIL')
