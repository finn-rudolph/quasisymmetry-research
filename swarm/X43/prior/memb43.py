# Last updated 2026-11-26 17:04 by the prior-art check X43 (Claude Opus 5.5)
"""X43: ideal membership f in J from msolve's reduced degrevlex basis of J (IN.ms.out, -g 2): Singular reduce(f, G)
with G declared a standard basis in the input's variable order (dp). For a unit with D = 1 this is the (T1f)
certificate theta^k in J_{k+1} over the whole parameter space (Lemma C' with D = 1).
usage: memb43.py IN.ms POLY"""
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve, singular
inp, f = sys.argv[1], sys.argv[2]
pi = msolve.parse_input(open(inp).read(), inp); order = list(pi.variables)
ans = msolve.read_answer(inp + '.out', 'g2'); assert ans.ok and not ans.is_unit, ans.status
code = ('ring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\npoly n = reduce(%s, G);\n'
        'print("MEMB " + string(n == 0));\nprint("NFTERMS " + string(size(n)));\n'
        % (pi.char, ','.join(order), ',\n'.join(g.replace(' ', '') for g in ans.basis), f))
run = singular.run(code, timeout=1800, max_rss_gb=2.5)
vals = {l.split()[0]: l.split()[1] for l in run.output.split('\n') if l.startswith(('MEMB', 'NFTERMS'))}
print('MEMB43 %s: %s in J: %s (normal form with %s terms; Singular ok %s, %.1f s; basis %d elements)'
      % (os.path.basename(inp), f, vals.get('MEMB', '?'), vals.get('NFTERMS', '?'), run.ok, run.seconds, len(ans.basis)))
sys.exit(0 if run.ok else 3)
