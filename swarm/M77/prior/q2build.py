"""M77 prior-art check (I48): the 1- and 2-jets in the normal variables x of qexp's raw stage-L conditions along the
symmetric jets L = {x = 0}, as coefficient tables over Z[h0, g0, a2..a(L-3)] (the same J as swarm/X41/prior/jL.py and
second.py: QEng(L, sym, sym, s0 = sym), stages 5..L).

For every raw condition F_i (55 at L = 10):
    F_i(y, x) = sum_j J_ij(y) x_j + sum_{j <= k} Q_ijk(y) x_j x_k + O(|x|^3),   F_i(y, 0) = 0 (checked),
y = (h0, g0, a2v, ..., a(L-3)v), x = (s0, s_j, nr_j, ni_j) in qexp's order. Q(v, v)_i = sum_{j <= k} Q_ijk v_j v_k is
second.py's b (the t^2 coefficient of F_i(y, t v)).

usage: q2build.py L OUT.pkl      writes {'L', 'yv', 'xs', 'labels', 'J': [(i, j, yexp, c)], 'Q': [(i, j, k, yexp, c)]}
                                  with integer c (the conditions are primitive over Z) and prints its sha256.
"""
import sys, os, time, pickle, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M31'))
import qexp

L, out = int(sys.argv[1]), sys.argv[2]
t0 = time.time()
E = qexp.QEng(L, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
names = E.names
occ = set(n for st, lab, f in E.conditions for i, n in enumerate(names) if f.degrees()[i])
xs = [n for n in names if n in occ and (n == 's0' or (n[0] == 's' and n.endswith('v')) or n.startswith('nr')
                                         or n.startswith('ni'))]
yv = ['h0', 'g0'] + [n for n in names if n in occ and n.startswith('a') and n.endswith('v')]
other = sorted(occ - set(xs) - set(yv))
assert not other, other
iy = [names.index(n) for n in yv]
ix = [names.index(n) for n in xs]
print('L=%d built %.1fs; %d conditions; x (%d) %s; y %s' % (L, time.time() - t0, len(E.conditions), len(xs), xs, yv),
      flush=True)
J, Q, labels = [], [], []
nterms = 0
for i, (st, lab, f) in enumerate(E.conditions):
    labels.append((st, lab))
    for mon, co in f.to_dict().items():
        nterms += 1
        xe = [mon[k] for k in ix]
        d = sum(xe)
        assert d >= 1, ('condition does not vanish on L', lab)
        if d > 2:
            continue
        c = int(co.p)
        assert int(co.q) == 1
        ye = tuple(mon[k] for k in iy)
        nz = [j for j, e in enumerate(xe) if e]
        if d == 1:
            J.append((i, nz[0], ye, c))
        elif len(nz) == 1:
            Q.append((i, nz[0], nz[0], ye, c))
        else:
            Q.append((i, nz[0], nz[1], ye, c))
data = {'L': L, 'yv': yv, 'xs': xs, 'labels': labels, 'J': J, 'Q': Q}
with open(out, 'wb') as fh:
    pickle.dump(data, fh, protocol=4)
h = hashlib.sha256(open(out, 'rb').read()).hexdigest()
print('terms %d; J terms %d; Q terms %d; wrote %s (%d bytes, sha256 %s) in %.1fs' % (
    nterms, len(J), len(Q), out, os.path.getsize(out), h, time.time() - t0))
