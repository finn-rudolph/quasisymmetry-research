# Last updated 2026-11-19 11:20 by M55 (Claude Opus 5.5)
"""Line system in MEMBERSHIP form (cert_line.py with key 'rhs') from an ax0_q.py export over Q (h symbolic): t = h;
jet variables = the active unknowns (minus --zero, restricted by --vars) and T2; rows = the export's equations (those
whose unknowns, after --zero, lie in --vars; all if --vars is absent) and T2*gM - 1 (guard gM != 0); rhs = the
coordinate c.  A certificate D(t) * c = sum C_i F_i then gives c = 0 at every jet with gM != 0 and D(h) != 0.
(M53's mkline_ax0.py writes the Rabinowitsch form T*c - 1 with rhs 1 instead.)
--zero a,b: those unknowns set to 0 first (proved to vanish by earlier links of the chain).
--set a=p/q: the unknown a set to the rational p/q (a branch); c = 1: rhs 1 (the system has no solution).
usage: mkline_mem.py EXPORT.json OUT.json c [--zero a,b] [--set a=p/q] [--vars v1,v2,...]"""
import sys, os, json, hashlib, lzma
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cert_line import write_system


def opt(name):
    return [x for x in sys.argv[sys.argv.index(name) + 1].split(',') if x] if name in sys.argv else []


exp_file, out, c = sys.argv[1], sys.argv[2], sys.argv[3]
zero, keepv = opt('--zero'), opt('--vars')
setv = {kv.split('=')[0]: Fraction(kv.split('=')[1]) for kv in opt('--set')}
raw = lzma.open(exp_file).read() if exp_file.endswith('.xz') else open(exp_file, 'rb').read()
E = json.loads(raw)
exp_sha = hashlib.sha256(raw).hexdigest()                      # of the uncompressed export
names = E['names']
ih = names.index('h')


def varset(terms):
    vs = set()
    for e in terms:
        ev = [int(x) for x in e.split(',')]
        if any(ev[names.index(z)] for z in zero):
            continue
        vs |= {names[j] for j, k in enumerate(ev) if k and j != ih and names[j] not in setv}
    return vs


unk = [n for n in E['active'] if n != 'h' and n not in zero and n not in setv and (not keepv or n in keepv)]
assert c == '1' or c in unk, 'the coordinate %s is not an unknown of the system' % c
jet = unk + ['T2']


def conv(terms):
    """export dict 'e1,..' -> coef  ->  dict (k, e) over jet; terms with a zeroed unknown dropped"""
    d = {}
    for e, co in terms.items():
        e = [int(x) for x in e.split(',')]
        if any(e[names.index(z)] for z in zero):
            continue
        co = Fraction(co)
        for a, val in setv.items():                       # M55: a branch a = val
            co *= val ** e[names.index(a)]
            e[names.index(a)] = 0
        assert all(e[j] == 0 for j, n in enumerate(names) if n != 'h' and n not in unk), 'unexpected variable'
        key = (e[ih], tuple(e[names.index(n)] for n in unk) + (0,))
        d[key] = d.get(key, 0) + co
    return {k: v for k, v in d.items() if v}


polys, labels = [], []
for i, eq in enumerate(E['equations']):
    vs = varset(eq)
    if not vs or (keepv and not vs <= set(keepv)):
        continue
    P = conv(eq)
    if P:
        polys.append(P); labels.append('E%d' % i)
one = (0, (0,) * len(jet))
G = {(k, e[:-1] + (1,)): v for (k, e), v in conv(E['gM']).items()}
G[one] = G.get(one, 0) - 1
polys.append(G); labels.append('T2*gM-1')
rhs = {tuple(1 if n == c else 0 for n in jet): Fraction(1)}     # c = '1': the constant 1
from cert_line import sha256_file
sha = write_system(out, 't', jet, polys, labels, dict(export=exp_file, export_sha256=exp_sha, target=c, form='membership',
                   zero=zero, set={a: str(v) for a, v in setv.items()}, vars=keepv, param='h'), rhs=rhs)
print('vars', jet, 'polys', len(polys), 'labels', ' '.join(labels), 'terms', sum(len(P) for P in polys),
      'max t-degree', max(k for P in polys for (k, e) in P), 'rhs', c, 'sha256', sha[:16])
