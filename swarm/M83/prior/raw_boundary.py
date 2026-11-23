# Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)
"""M83 prior-art test, step 4: raw-coordinate boundary points at a parameter point, mod p. M52's stage-9 core rows
c0..c11 without c6 (the only a5v row), raw unknowns a2v, a3v, a4v, s1v, nr2, nr3 (no ratio, nothing inverted but the
guards, which are units at the point). Reports: the part off L = {s1v = nr2 = nr3 = 0} (saturation by I_L) and its
points with nr2 = 0 (limits of sheets that leave the chart through nr2 -> 0 with finite raw coordinates and land off L).
usage: raw_boundary.py P h0 g0 [h0 g0 ...]"""
import sys, os, json, subprocess
from flint import nmod_mpoly_ctx, Ordering
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
P = int(sys.argv[1]); pts = [(int(sys.argv[i]), int(sys.argv[i + 1])) for i in range(2, len(sys.argv), 2)]
d = json.load(open(os.path.join(ROOT, 'swarm/M52/work/core_iia_L10_nr2_top_allow.json')))
cn = d['names']; ci = {n: i for i, n in enumerate(cn)}
ctx = nmod_mpoly_ctx.get(cn, P, Ordering.degrevlex)
def conv(terms):
    dd = {}
    for m, c in terms:
        num, _, den = c.partition('/')
        dd[tuple(m)] = int(num) * pow(int(den) if den else 1, -1, P) % P
    return ctx.from_dict(dd)
rows = [conv(t) for k, t in enumerate(d['stage9']['polys']) if k != 6]
V = ['a2v', 'a3v', 'a4v', 's1v', 'nr2', 'nr3']
body = ['LIB "elim.lib";\nproc SAT(ideal I, ideal J) { def S = sat(I, J); if (typeof(S) == "list") { ideal R = S[1]; } else { ideal R = S; } return(std(R)); }']
for h0, g0 in pts:
    fs = [f.subs({ci['h0']: h0 % P, ci['g0']: g0 % P}) for f in rows]
    def ps(f):
        out = []
        for e, c in zip(f.monoms(), f.coeffs()):
            assert all(e[i] == 0 for i, n in enumerate(cn) if n not in V)
            out.append('%d%s' % (int(c), ''.join('*%s^%d' % (n, e[ci[n]]) for n in V if e[ci[n]])))
        return '+'.join(out) if out else '0'
    body.append('ring r = %d, (%s), dp;\nideal I = %s;\nideal G = std(I);\nideal S = SAT(G, ideal(s1v, nr2, nr3));\n'
                'ideal S0 = std(S + ideal(nr2));\nideal SL = std(S + ideal(s1v, nr2, nr3));\n'
                'print("(%d,%d): raw stage-9: dim " + string(dim(G)) + "; off L: dim " + string(dim(S)) + " vdim " + string(vdim(S)) + '
                '"; off L with nr2 = 0: dim " + string(dim(S0)) + " vdim " + string(vdim(S0)) + "; closure of the part off L meets L: dim " + string(dim(SL)) + " vdim " + string(vdim(SL)));\nkill r;'
                % (P, ','.join(V), ',\n'.join(ps(f) for f in fs), h0, g0))
f = os.path.join(os.environ.get('M83_SCR', '/tmp'), 'rawb.sing')
open(f, 'w').write('\n'.join(body) + '\nquit;\n')
r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=1500)
print(r.stdout, r.stderr[-800:])
