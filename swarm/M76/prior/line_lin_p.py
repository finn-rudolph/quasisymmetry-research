# Last updated 2026-11-23 08:25 by the prior-art checker of M76 (Claude Opus 5.5): copy of swarm/M75/review/line_lin.py with the ring in characteristic 65521 (mod-p version of the referee test)
"""Referee test: M75's linear criterion (theorem.md Prop. 1) on the five lines outside X41's chart, exactly over Q.
X41's line reductions (swarm/X41/runs/guard11_<line>.json.gz; (h0, g0) = (tau, c tau) or (0, tau); pivots rational
multiples of powers of tau; rows linear in all normal columns) with the s0 column dropped: every residual row is
sum_k N_k(tau, a2) * mu_k(a3, .., a8) * u_k. Singular module std over Q[tau, t] (t = a2) of the rows of N; for each
remaining normal column u_j: is tau^e * e_(u_j) in the module for some e <= EMAX? If so for every j, then for every
tau != 0 and every a2 the coordinate vectors e_(u_j) lie in the row space of N(tau, a2), hence no background carries a
kernel vector with v_s0 = 0 on the whole punctured line (on h0 = 0: modulo the tail, the free column ni8, which does
not occur in the residual rows). Exact (Singular std over Q), relative to X41's line reductions.
usage: line_lin.py line [maxstage=11] [timeout=1200]     line in g_m16, g_m8, g_2, g_8, hzero"""
import sys, gzip, json, subprocess, time
import sympy as sp

line = sys.argv[1]
maxstage = int(sys.argv[2]) if len(sys.argv) > 2 else 11
timeout = float(sys.argv[3]) if len(sys.argv) > 3 else 1200
EMAX = 80
d = json.loads(gzip.open('swarm/X41/runs/guard11_%s.json.gz' % line).read())
par = d['par']
assert par[0] == 'tau' and par[1] == 'a2v', par
S = {n: sp.Symbol(n) for n in par}
tau, a2 = S['tau'], S['a2v']
hi = [S[n] for n in par[2:]]                      # a3v .. a8v
res = [r for r in d['residual'] if r['st'] <= maxstage]
ucols = sorted(set(c for r in res for c in r['r'] if c != 's0'))
assert 'ni8' not in ucols
rows, keys = [], set()
for r in res:
    ent = {}
    for c in ucols:
        if c not in r['r']:
            continue
        P = sp.Poly(sp.sympify(r['r'][c], locals=S), *hi)
        for mon, co in zip(P.monoms(), P.coeffs()):
            k = (mon, c)
            ent[k] = sp.expand(ent.get(k, 0) + co)
    ent = {k: v for k, v in ent.items() if v != 0}
    if ent:
        rows.append(ent); keys |= set(ent)
cols = sorted(keys, key=lambda k: (sum(k[0]) > 0, k))


def sing(v):
    if v == 0:
        return '0'
    P = sp.Poly(v, tau, a2)
    return '+'.join('(%s)*tau^%d*t^%d' % (sp.Rational(c), m[0], m[1]) for m, c in zip(P.monoms(), P.coeffs()))


L = ['ring R = 65521,(tau,t),(c,dp);', 'option(redSB);', 'module M;']
for i, ent in enumerate(rows):
    L.append('M[%d] = [%s];' % (i + 1, ','.join(sing(ent.get(k, sp.Integer(0))) for k in cols)))
L.append('module G = std(M);')
L.append('int e; int found;')
for c in ucols:
    j = cols.index(((0,) * len(hi), c)) + 1
    L.append('found = -1; for (e = 0; e <= %d; e++) { if (size(reduce(tau^e*gen(%d), G)) == 0) { found = e; break; } }' % (EMAX, j))
    L.append('print("REF %s " + string(found));' % c)
L.append('print("REF gens " + string(size(G)));')
L.append('quit;')
path = '/tmp/claude-1000/-home-d92-Code-mhd/24c40a45-0d84-4761-b9b8-3c89362ac9a3/scratchpad/linelin_%s_%d_p65521.sing' % (line, maxstage)
open(path, 'w').write('\n'.join(L) + '\n')
t0 = time.time()
try:
    out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=timeout)
    txt = out.stdout + out.stderr
    assert '?' not in txt, txt[:500]
    ans = [l for l in out.stdout.splitlines() if l.startswith('REF')]
except subprocess.TimeoutExpired:
    ans = ['NO ANSWER (timeout %.0f s)' % timeout]
print('line %s %s, stage <= %d: %d residual rows, columns u = %s, %d monomial columns; Singular module std over F_65521[tau, a2] '
      '(%.1f s): %s   [REF u e: tau^e * e_u in the module (e >= 0: e_u in the row space at every tau != 0, every a2); '
      '-1: not for e <= %d]' % (line, d['parameterization'], maxstage, len(rows), ucols, len(cols), time.time() - t0, ans, EMAX))
