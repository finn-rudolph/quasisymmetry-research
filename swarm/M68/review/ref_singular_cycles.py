"""Referee of M68, T1 second leg: Frobenius cycle types at sample points recomputed WITHOUT msolve: Singular std of
CORE10's core[0..4] at the point, the multiplication matrix of M68's linear form u on the quotient (kbase), its
characteristic polynomial and factor degrees (python-flint).  The cycle type is the factor pattern when the
characteristic polynomial is squarefree.  Compared with M68's msolve pattern at the same point (frob_p*.jsonl).
usage: python ref_singular_cycles.py FILE.jsonl K   (the first K records with vdim 536 and a squarefree eliminant)"""
import sys, json, subprocess, time
sys.path.insert(0, 'swarm/M46')
import m46lib
from flint import nmod_mpoly_ctx, nmod_mat
core = m46lib.load_core('stage10')
X = m46lib.X
fn, K = sys.argv[1], int(sys.argv[2])
recs = [json.loads(l) for l in open(fn) if l.startswith('{')]
recs = [r for r in recs if r.get('vdim') == 536 and r.get('sqfree')][:K]
for r in recs:
    t0 = time.time()
    p = int(fn.split('_p')[-1].split('.')[0])
    C = nmod_mpoly_ctx.get(X, p, 'degrevlex')
    h, g, s = r['pt']
    F = []
    for i in range(5):
        d = {}
        for e, v in core[i].items():
            c = sum(cc * pow(h, a[0], p) * pow(g, a[1], p) * pow(s, a[2], p) for a, cc in v.items()) % p
            if c:
                d[tuple(e)] = c
        F.append(C.from_dict(d))
    u = ' + '.join('%d*%s' % (c, x) for c, x in zip(r['lin'], X))
    Ls = ['ring R = %d, (%s), dp;' % (p, ','.join(X)), 'option(redSB);']
    Ls += ['poly f%d = %s;' % (i, str(F[i]).replace('**', '^')) for i in range(5)]
    Ls += ['ideal G = std(ideal(f0,f1,f2,f3,f4));', 'int n = vdim(G);', 'print("VDIM " + string(n));',
           'ideal K = kbase(G); poly T = %s; ideal TK = T*K;' % u, 'matrix MT = coeffs(reduce(TK, G), K);',
           'int i; int j; string z;',
           'for (j = 1; j <= ncols(MT); j++) { z = ""; for (i = 1; i <= nrows(MT); i++) { z = z + string(MT[i, j]) + " "; } print("MT " + z); }',
           'quit;']
    out = subprocess.run(['Singular', '-q'], input='\n'.join(Ls), capture_output=True, text=True, timeout=1200).stdout.splitlines()
    n = [int(l.split()[1]) for l in out if l.startswith('VDIM')][0]
    mt = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('MT')]
    M = nmod_mat(n, n, [mt[j][i] for i in range(n) for j in range(n)], p)
    cp = M.charpoly()
    sq = cp.gcd(cp.derivative()).degree() == 0
    pat = sorted((f.degree() for f, e in cp.factor()[1] for _ in range(e)), reverse=True)
    print('p %d pt %s: Singular vdim %d, charpoly squarefree %s, pattern %s; msolve pattern %s; equal: %s (%.1f s)' % (
        p, r['pt'], n, sq, pat, r['pattern'], pat == r['pattern'], time.time() - t0), flush=True)
