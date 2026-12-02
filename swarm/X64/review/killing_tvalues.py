"""X64 referee: F_p-rational Killing points at fixed delta (for a positive-control t-slice in a cluster job).
For each delta in a list, solve the lane's equilibrium equations (killing_r4.py) and print the F_p-rational (t, a)."""
import sys
sys.path.insert(0, sys.argv[1])
from flint import nmod_mpoly_ctx, nmod_poly
from r4_mod import Model
m = Model()
p, h = m.p, m.params['hF']
deltas = [m.delta] + [int(x) for x in sys.argv[2:]]
for delta in deltas:
    ctx = nmod_mpoly_ctx.get(('a', 't'), modulus=p)
    a, t = ctx.gens()
    C = h - a * a
    D = (a + delta * t) ** 2 - h
    inv = pow(2 * delta, -1, p)
    cn, dn = C * inv, D * inv
    un = 2 * (a * t - 2 * cn)
    vals = [t, a, cn, dn, un, -un, ctx.constant(0)]
    sols = []
    # use the field components evaluated on the formula, as in killing_r4.py
    field = m.field
    # evaluate field at symbolic (t,a): denominators are powers of t from c = cn/t, d = dn/t, u = un/t
    def pull(f):
        n = max((sum(e[2:6]) for e, _ in f.terms() if not e[6]), default=0)
        tot = ctx.constant(0)
        for e, cf in f.terms():
            if e[6]:
                continue
            term = ctx.constant(int(cf)) * t ** (e[0] + n - sum(e[2:6]))
            for idx, ex in zip(range(1, 6), e[1:6]):
                if ex:
                    term *= vals[idx] ** ex
            tot += term
        return tot
    eqs = [pull(f) for f in field]
    eqs = [f for f in eqs if f]
    # resultant in a of the two nontrivial equations, then roots in t
    r = eqs[0].resultant(eqs[-1], 0)
    coeffs = [0] * (r.degrees()[1] + 1)
    for e, c in r.terms():
        coeffs[e[1]] = int(c)
    R = nmod_poly(coeffs, p)
    roots = []
    for fac, mult in R.factor()[1]:
        if fac.degree() == 1:
            roots.append((-int(fac[0]) * pow(int(fac[1]), -1, p)) % p)
    for t0 in roots:
        if t0 == 0:
            continue
        for a0 in range(p):
            pt = [a0, t0]
            if all(int(f(*pt)) == 0 for f in eqs):
                c0 = int(cn(*pt)) * pow(t0, -1, p) % p
                d0 = int(dn(*pt)) * pow(t0, -1, p) % p
                if c0 and d0:
                    sols.append((t0, a0))
    print('delta', delta, 'F_p-rational Killing points (t, a):', sols, flush=True)
