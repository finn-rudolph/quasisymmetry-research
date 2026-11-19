# Last updated 2026-11-19 10:58 by M55 (copy of swarm/M53/mkline_ax0.py: Rabinowitsch form T*f - 1, rhs 1; imports M55 cert_line)
"""Line system (cert_line.py format) from an ax0_q.py export over Q (h symbolic): t = h; jet variables = the active
unknowns, T2 (guard g_M != 0: T2*g_M - 1) and T (target: T*f - 1).  --zero a,b: those unknowns set to 0 first (a chain:
they were proved to vanish by earlier certificates).  f = an unknown name or a target name of the export.
usage: mkline_ax0.py EXPORT.json OUT.json f [--zero a,b]"""
import sys, json
from fractions import Fraction
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cert_line import write_system, sha256_file

exp_file, out, f = sys.argv[1], sys.argv[2], sys.argv[3]
zero = sys.argv[sys.argv.index('--zero') + 1].split(',') if '--zero' in sys.argv else []
import hashlib, lzma
raw = lzma.open(exp_file).read() if exp_file.endswith('.xz') else open(exp_file, 'rb').read()
E = json.loads(raw)
exp_sha = hashlib.sha256(raw).hexdigest()                      # of the uncompressed export
names = E['names']
ih = names.index('h')
unk = [n for n in E['active'] if n != 'h' and n not in zero]
jet = unk + ['T2', 'T']
def conv(terms, extra=None):
    """dict 'e1,..' -> coef  ->  dict (k, e) over jet; terms with a zeroed unknown dropped"""
    d = {}
    for e, c in terms.items():
        e = [int(x) for x in e.split(',')]
        if any(e[names.index(z)] for z in zero):
            continue
        assert all(e[j] == 0 for j, n in enumerate(names) if n != 'h' and n not in unk and n not in zero), 'unexpected variable'
        key = (e[ih], tuple(e[names.index(n)] for n in unk) + (0, 0))
        d[key] = d.get(key, 0) + Fraction(c)
    return {k: v for k, v in d.items() if v}
def times_var(P, pos):
    return {(k, e[:pos] + (e[pos] + 1,) + e[pos + 1:]): c for (k, e), c in P.items()}
polys, labels = [], []
for i, eq in enumerate(E['equations']):
    P = conv(eq)
    if P:
        polys.append(P); labels.append('E%d' % i)
one = (0, (0,) * len(jet))
G = times_var(conv(E['gM']), len(unk)); G[one] = G.get(one, 0) - 1
polys.append(G); labels.append('T2*gM-1')
if f in unk:
    tf = {(0, tuple(1 if n == f else 0 for n in unk) + (0, 0)): Fraction(1)}
else:
    tf = conv(E['targets'][f])
Tf = times_var(tf, len(unk) + 1); Tf[one] = Tf.get(one, 0) - 1
polys.append(Tf); labels.append('T*%s-1' % f)
sha = write_system(out, 't', jet, polys, labels, dict(export=exp_file, export_sha256=exp_sha, target=f,
                   zero=zero, param='h'))
print('vars', jet, 'polys', len(polys), 'terms', sum(len(P) for P in polys), 'max t-degree',
      max(k for P in polys for (k, e) in P), 'sha256', sha[:16])
