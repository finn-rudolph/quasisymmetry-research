# Last updated 2026-11-26 17:08 by the prior-art check X43 (Claude Opus 5.5)
"""X43: a unit's boundary ideal J_1 = I + theta over the function field F_p(h0, g0) (Singular std, ring
(p, h0, g0), dp; the guard row and zg dropped: h0 g0 (8h0 + g0) is a unit there): size of the basis, vdim, and the
degrees of the leading coefficients (whose zero curves contain the plane's special locus of the unit). A cost probe of
the plane's e-type units (Bs, Bn; R11 I65, I68), mod p only.
usage: ffstd43.py IN.ms THETA        (IN from gen43.py unit ... --k 0: rows, theta^1, guard)"""
import sys, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve, singular
inp, theta = sys.argv[1], sys.argv[2]
pi = msolve.parse_input(open(inp).read(), inp); V = list(pi.variables); P = pi.char
iz = V.index('zg'); ih, ig = V.index('h0'), V.index('g0')
xs = [v for v in V if v not in ('zg', 'h0', 'g0')]
def fmt(d):
    out = []
    for e, c in d.items():
        m = '*'.join(('%s^%d' % (V[i], x)) if x > 1 else V[i] for i, x in enumerate(e) if x)
        out.append('%d%s' % (int(c), ('*' + m) if m else ''))
    return '+'.join(out) if out else '0'
polys = [d for d in pi.polys if not any(e[iz] for e in d)]
code = ('ring r = (%d, h0, g0), (%s), dp;\noption(redSB);\nideal J = %s;\nideal G = std(J);\n'
        'print("NGB " + string(size(G)));\nprint("VDIM " + string(vdim(G)));\nprint("DIM " + string(dim(G)));\n'
        'int i; for (i = 1; i <= size(G); i++) { print("LC " + string(leadcoef(G[i]))); }\n'
        % (P, ','.join(xs), ',\n'.join(fmt(d) for d in polys)))
run = singular.run(code, timeout=float(os.environ.get('X43_TMO', 900)), max_rss_gb=2.5)
vals = [l for l in run.output.split('\n') if l.startswith(('NGB', 'VDIM', 'DIM'))]
lcs = [l[3:] for l in run.output.split('\n') if l.startswith('LC ')]
nonconst = [s for s in lcs if re.search('[hg]', s)]
print('FFSTD43 %s: ok %s (%s), %.0f s, peak %.2f GB; %s; %d leading coefficients non-constant in F_p(h0, g0), longest %d chars'
      % (os.path.basename(inp), run.ok, run.reason, run.seconds, (run.peak_rss_kb or 0) / 1048576, ' '.join(vals),
         len(nonconst), max((len(s) for s in nonconst), default=0)))
sys.exit(0 if run.ok else 3)
