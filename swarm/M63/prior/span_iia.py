"""M63 prior-art test (brief writer): (AX)(ii-a), M52's chart AN (ratio) at a parameter point mod p.
Input: a chart file written by chart_m52.py (a copy of swarm/M52/chart.py writing under swarm/M63/prior/work) with
--spec plane --chart AN --ratio 1 --at h0=..,g0=.. .  V9 = V(stage-9 rows c0,c1,c3,c4,c5,c8,c9,c10,c11 + inverse)
(M52: fibre degree 338).  As span_i.py: vdim, radicality (finduni), NFs of the stage-10 rows modulo std(I_9), their
k-span, which vanish, the relations, vdim(I_9 + f).
usage: swarm/sw run M63 swarm/M63/prior/span_iia.py FILE.ms LABELS(comma list, in file order)
Last updated 2026-11-21 by the brief writer of M63 (Claude Opus 5.5)
"""
import sys, subprocess, time, random
sys.path.insert(0, '.')
from qslib import msolve
from flint import nmod_mat

path, labels = sys.argv[1], sys.argv[2].split(',')
P = msolve.parse_input(open(path).read())
p = P.char
names = list(P.variables)
zt = names.index('zt')
inv = [f for f in P.polys if any(m[zt] for m in f)]
F = [f for f in P.polys if not any(m[zt] for m in f)]
assert len(inv) == 1 and len(F) == len(labels)
base = ['c0', 'c1', 'c3', 'c4', 'c5', 'c8', 'c9', 'c10', 'c11']


def stext(f):
    t = []
    for m, c in f.items():
        mon = '*'.join('%s^%d' % (names[i], e) if e > 1 else names[i] for i, e in enumerate(m) if e)
        t.append('%d*%s' % (c % p, mon) if mon else '%d' % (c % p))
    return ' + '.join(t) if t else '0'


L = ['ring r = %d, (%s), dp;' % (p, ','.join(names)), 'option(redSB);']
L.append('poly zinv = %s;' % stext(inv[0]))
for l, f in zip(labels, F):
    L.append('poly %s = %s;' % (l, stext(f)))
st10 = [l for l in labels if l not in base]
L += ['ideal I9 = %s, zinv;' % ','.join(base), 'ideal G = std(I9);', 'int n = vdim(G);',
      'print("VDIM " + string(n));', 'ideal K = kbase(G);']
co = [random.randrange(1, p) for _ in range(len(names) - 1)]
lin = ' + '.join('%d*%s' % (c, v) for c, v in zip(co, names[:-1]))
L += ['ring r2 = %d, (%s,t), dp;' % (p, ','.join(names[:-1])),
      'map ph = r, %s, t - (%s);' % (','.join(names[:-1]), lin),
      'ideal G2 = std(ph(G));', 'ideal U = finduni(G2);', 'poly u = U[%d];' % len(names),
      'print("UNI deg " + string(deg(u)) + " gcd(u,u\') deg " + string(deg(gcd(u, diff(u, t)))));', 'setring r;']
L.append('ideal T = %s;' % ','.join(st10))
L += ['matrix M = coeffs(reduce(T, G), K);', 'print("SHAPE " + string(nrows(M)) + " " + string(ncols(M)));',
      'int i; int j; string s;',
      'for (j = 1; j <= ncols(M); j++) { s = ""; for (i = 1; i <= nrows(M); i++) { s = s + string(M[i, j]) + " "; } '
      'print("COL " + s); }']
for l in st10:
    L.append('print("VZ %s " + string(vdim(std(G + %s))));' % (l, l))
L.append('quit;')
t0 = time.time()
r = subprocess.run(['Singular', '-q'], input='\n'.join(L), capture_output=True, text=True, timeout=3000)
out = r.stdout.splitlines()
if r.returncode:
    print('SINGULAR rc', r.returncode, r.stderr[-500:])
for l in out:
    if l.startswith(('VDIM', 'UNI', 'SHAPE')):
        print(l)
cols = [[int(x) % p for x in l.split()[1:]] for l in out if l.startswith('COL')]
n = len(cols[0])
print('singular %.1f s' % (time.time() - t0))
print('vdim(I9 + f):', ' '.join('%s:%s' % (l.split()[1], l.split()[2]) for l in out if l.startswith('VZ')))
zero = [st10[i] for i, c in enumerate(cols) if not any(c)]
nz = [i for i, c in enumerate(cols) if any(c)]
Mnz = nmod_mat([[cols[j][i] for j in nz] for i in range(n)], p)
print('stage-10 rows:', st10)
print('NF zero (in I_9 at this point):', zero)
print('rank of the non-zero NFs:', Mnz.rank(), 'of', len(nz), [st10[i] for i in nz])
ker, dk = Mnz.nullspace()
rels = []
for c in range(dk):
    v = [int(ker[i, c]) for i in range(len(nz))]
    piv = next(i for i in range(len(v)) if v[i])
    iv = pow(v[piv], p - 2, p)
    v = [(x * iv) % p for x in v]
    v = [x if x <= p // 2 else x - p for x in v]
    rels.append({st10[nz[i]]: v[i] for i in range(len(v)) if v[i]})
print('relations among the non-zero NFs (constants mod p):', rels)
