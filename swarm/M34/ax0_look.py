"""Look at a (reduced) msolve input of the (AX0) systems: factor the small equations (python-flint, mod p)."""
import sys
from flint import nmod_mpoly_ctx
fn = sys.argv[1]; maxterms = int(sys.argv[2]) if len(sys.argv) > 2 else 40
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
out = []
for i, t in enumerate(body.split(',')):
    nt = t.count('+') + 1
    if nt > maxterms or not t.strip():
        continue
    f = parse(t)
    c, fs = f.factor()
    out.append((nt, i, fs))
for nt, i, fs in sorted(out, key=lambda t: t[0]):
    s = ' * '.join('(%s)%s' % (str(f)[:260], '^%d' % m if m > 1 else '') for f, m in fs)
    print('eq %d (%d terms): %s' % (i, nt, s[:1000]))
