"""Referee: direct check of census hits of M63 e6 by vdim(std(I_9 + core[i])) in Singular (not the gcd method)."""
import sys, subprocess, time
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import nmod_mpoly_ctx
p = int(sys.argv[1])
cases = [tuple(int(a) for a in c.split(',')) for c in sys.argv[2:]]   # h,g,s,i
core = m46lib.load_core('stage10')
X = m46lib.X
C = nmod_mpoly_ctx.get(X, p, 'degrevlex')
def at(f, pt):
    d = {}
    for e, v in f.items():
        c = 0
        for a, cc in v.items():
            c = (c + cc * pow(pt[0], a[0], p) * pow(pt[1], a[1], p) * pow(pt[2], a[2], p)) % p
        if c:
            d[tuple(e)] = c
    return C.from_dict(d)
for h, g, s, i in cases:
    t0 = time.time()
    F = [at(f, (h, g, s)) for f in core]
    Ls = ['ring r = %d, (%s), dp;' % (p, ','.join(X))]
    for k in list(range(5)) + [i]:
        Ls.append('poly f%d = %s;' % (k, str(F[k]).replace('**', '^')))
    Ls += ['ideal G = std(ideal(f0,f1,f2,f3,f4));', 'print("VDIM9 " + string(vdim(G)));',
           'ideal H = std(G + ideal(f%d));' % i, 'print("VDIMF " + string(vdim(H)));', 'quit;']
    r = subprocess.run(['Singular', '-q'], input='\n'.join(Ls), capture_output=True, text=True, timeout=1200)
    print('(%d,%d,%d) mod %d, core[%d]: %s  (%.0f s)' % (h, g, s, p, i, ' '.join(l for l in r.stdout.split('\n') if l.startswith('VDIM')), time.time() - t0), flush=True)
