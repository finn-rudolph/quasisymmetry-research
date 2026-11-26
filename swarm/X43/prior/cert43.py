# Last updated 2026-11-26 17:04 by the prior-art check X43 (Claude Opus 5.5)
"""X43: the (T1f) certificate polynomial D(t) of M83's work/t1cert.py (Lemma C / C') from a reduced degrevlex basis
that msolve already wrote (IN.ms.out, -g 2): normal forms of t^i theta^k modulo G in Singular (G declared a standard
basis, ring dp in the input's variable order), the first F_p-linear relation gives D(t) with D(t) theta^k in J, then
reduce(D theta^k, G) == 0 is checked. Works on a Kummer-substituted input as well: J' ∩ F_p[original variables] = J
(K[y] is free over K[x], fact 7ec0b7a5), and D(t) theta^k involves no substituted variable.
usage: cert43.py IN.ms THETA K [maxdeg]      (THETA e.g. 'T*U'; the parameter is the input's variable 't')"""
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve, singular
from flint import nmod_mat, nmod_poly
inp, theta, k = sys.argv[1], sys.argv[2], int(sys.argv[3]); maxdeg = int(sys.argv[4]) if len(sys.argv) > 4 else 96
pi = msolve.parse_input(open(inp).read(), inp); P = pi.char; order = list(pi.variables); assert order[-1] == 't'
ans = msolve.read_answer(inp + '.out', 'g2'); assert ans.ok and not ans.is_unit, ans.status
gens = ',\n'.join(g.replace(' ', '') for g in ans.basis)
thk = '(%s)^%d' % (theta, k)
NF = {}; D = None; lo = 0; step = 24; mons = {}
while lo <= maxdeg and D is None:
    start = 'reduce(%s, G)' % thk if lo == 0 else 't*(%s)' % NF[lo - 1]
    code = ('ring r = %d, (%s), dp;\noption(redSB);\nideal G = %s;\nattrib(G, "isSB", 1);\npoly n = %s;\nint i;\n'
            'for (i = %d; i <= %d; i++) { n = reduce(n, G); %s n = t * n; }\n'
            % (P, ','.join(order), gens, start, lo, lo + step - 1,
               'print("NF " + string(i) + " " + string(n));'))
    run = singular.run(code, timeout=1800, max_rss_gb=2.5)
    if not run.ok:
        print('CERT43 %s: Singular not ok (%s)' % (inp, run.reason)); sys.exit(3)
    out = run.output
    for l in out.split('\n'):
        if l.startswith('NF '):
            _, i, s = l.split(' ', 2); NF[int(i)] = s.strip()
    assert all(i in NF for i in range(lo, lo + step)), sorted(NF)[-3:]
    vecs = []
    for i in range(lo + step):
        d = msolve.parse_polynomial(NF[i], order) if NF[i] != '0' else {}
        for e in d: mons.setdefault(e, len(mons))
        vecs.append(d)
    for i in range(lo + step):
        sub = nmod_mat(max(len(mons), 1), i + 1, P)
        for c_ in range(i + 1):
            for e, c in vecs[c_].items(): sub[mons[e], c_] = int(c) % P
        X, nul = sub.nullspace()
        if nul > 0:
            d = [int(X[j, 0]) for j in range(i + 1)]; assert d[i] != 0
            inv = pow(d[i], -1, P); D = [x * inv % P for x in d]; break
    lo += step
if D is None:
    print('CERT43 %s: no relation up to t^%d: unfinished' % (inp, lo - 1)); sys.exit(3)
Ds = '+'.join('%d*t^%d' % (c, i) for i, c in enumerate(D) if c)
code = ('ring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\npoly D = %s;\nprint("CERT " + string(reduce(D * %s, G) == 0));\n'
        % (P, ','.join(order), gens, Ds, thk))
run = singular.run(code, timeout=1800, max_rss_gb=2.5)
out = run.output
ok = [l for l in out.split('\n') if l.startswith('CERT ')]
Dp = nmod_poly(D, P)
fac = Dp.factor()[1] if Dp.degree() > 0 else []
roots = sorted(int(-f[0] * pow(int(f[1]), -1, P) % P) for f, m in fac if f.degree() == 1)
print('CERT43 %s: theta = %s, k = %d: D(t) of degree %d; reduce(D theta^k, G) == 0: %s; F_p-roots of D: %s; factor degrees %s'
      % (os.path.basename(inp), theta, k, Dp.degree(), ok[0].split()[1] if ok else '?', roots, sorted(f.degree() for f, m in fac)))
