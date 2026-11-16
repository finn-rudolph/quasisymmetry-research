"""Zero strain + umbilic, symmetric sub-case over Q: if U_re = k^2 - k' = 0 on the line (k = 1: k' = 1, k'' = 2, k''' = 6,
k'''' = 24), the eight level-3 polynomials become polynomials in (a, g) only; their gcd, and U_im."""
import sys
exec(open('swarm/M25/q_s0h0b.py').read().split("vars_ = ['k4'")[0])
sub = {'k1': 1, 'k2': 2, 'k3': 6, 'k4': 24}
def spec(f):
    d = {}
    for m, c in f.to_dict().items():
        mm = dict(zip(names, m))
        co = c
        for kname, val in sub.items():
            co = co * fmpq(val) ** mm[kname]
            mm[kname] = 0
        key = tuple(mm[x] for x in names)
        d[key] = d.get(key, 0) + co
    return ctx.from_dict({kk: c for kk, c in d.items() if c != 0})
G = None
for nm in out:
    f = spec(out[nm])
    fac = f.factor() if not f.is_zero() else (0, [])
    print('%-8s at U_re = 0: %s' % (nm, 'ZERO' if f.is_zero() else ' * '.join('(%s)^%d' % (str(q) if len(str(q)) < 200 else '%d terms' % len(q), e_) for q, e_ in fac[1])))
    if nm not in ('Ure', 'Uim') and not f.is_zero():
        G = f if G is None else G.gcd(f)
print('gcd of the eight specialised polynomials:', G.factor() if G is not None else None)
