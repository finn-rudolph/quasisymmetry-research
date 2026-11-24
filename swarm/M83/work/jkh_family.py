# Last updated 2026-11-23 19:39 by M83 (Claude Fable 5.2)
"""M83: the weighted-homogeneous order-k boundary ideal J_k^h of a chart-N line system as a family over the line
(t an unknown of weight 0, block order (jets, x0) >> t by msolve -e 6, DRL inside the block), mod p. Timing and
size only: the input of a modular (Arnold-type) reconstruction of the Groebner basis over Q(t), which for a
HOMOGENEOUS ideal is verified by (a) G is a Groebner basis, (b) the generators reduce to 0, (c) equal leading
monomials modulo one prime (Hilbert functions; theorem.md Sec. 3).
usage: jkh_family.py SYS.json P w_a2v,..,w_nr3 k SCRATCH"""
import sys, json, os, hashlib
from qslib import msolve
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); w = [int(x) for x in sys.argv[3].split(',')]; k = int(sys.argv[4]); scr = sys.argv[5]
polys = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (int(kk),) + tuple(e[:5]); d[key] = (d.get(key, 0) + int(c)) % P
    d = {a: v for a, v in d.items() if v}
    D = max(sum(x * y for x, y in zip(w, a[1:])) for a in d)
    r = {}
    for a, v in d.items():
        i = D - sum(x * y for x, y in zip(w, a[1:]))
        if i < k: r[a[1:] + (i, a[0])] = v
    polys.append(r)
polys.append({(0, 0, 0, 0, 0, k, 0): 1})
order = ['a2v', 'a3v', 's1v', 'nr2', 'nr3', 'x0', 't']
path = os.path.join(scr, 'jkh_family_%d_k%d.ms' % (P, k))
msolve.write_input(path, polys, P, order)
run = msolve.run_msolve(path, timeout=800, mode='g2', threads=2, elim=6)
a = run.answer
print('p = %d, w = %s, k = %d, J_k^h over the line, msolve -e 6: %s %s; %d elements; %.1f s; max RSS %s kB; output %d bytes' %
      (P, w, k, a.status, a.reason, len(a.basis) if a.ok else 0, run.seconds, run.max_rss_kb, os.path.getsize(path + '.out') if os.path.exists(path + '.out') else 0), flush=True)
if a.ok:
    lm = sorted(set(m.replace(' ', '') for m in a.leading_monomials()))
    print('   leading monomials (block order, t included): %d, sha256 %s' % (len(lm), hashlib.sha256('\n'.join(lm).encode()).hexdigest()[:16]))
