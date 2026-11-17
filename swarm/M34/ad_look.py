"""structure of an adapted (AX0) msolve input: for every equation: terms, degree, factorisation pattern, linear part in the
non-symmetric unknowns (coefficients = polynomials in the parameters h0, a_i)."""
import sys
from flint import nmod_mpoly_ctx
fn = sys.argv[1]
lines = open(fn).read().split('\n')
vs = lines[0].split(','); p = int(lines[1])
body = ''.join(lines[2:])
C = nmod_mpoly_ctx.get(vs, p, 'degrevlex')
ix = {v: i for i, v in enumerate(vs)}
def parse(t):
    d = {}
    for term in t.split('+'):
        fs = term.split('*')
        c = int(fs[0]); m = [0] * len(vs)
        for f in fs[1:]:
            if '^' in f:
                v, e = f.split('^'); m[ix[v]] += int(e)
            else:
                m[ix[f]] += 1
        d[tuple(m)] = (d.get(tuple(m), 0) + c) % p
    return C.from_dict(d)
unk = [v for v in vs if v[0] == 'n' or (v[0] == 's' and v != 's0')]
ui = [ix[v] for v in unk]
print('unknowns:', unk)
for i, t in enumerate(body.split(',')):
    if not t.strip() or 'T' in t:
        continue
    f = parse(t)
    c, fs = f.factor()
    # lowest total degree in the unknowns and the linear part
    lin = {}
    mind = 99
    for m, co in f.to_dict().items():
        du = sum(m[j] for j in ui)
        mind = min(mind, du)
        if du == 1:
            v = [vs[j] for j in ui if m[j]][0]
            lin[v] = lin.get(v, 0) + 1
    print('eq %2d: %5d terms, deg %2d, factors %s, min unknown-degree %d, linear part in %s' % (
        i, len(f), f.total_degree(), [(len(q), e) for q, e in fs], mind, {v: n for v, n in lin.items()}))
