# Last updated 2026-11-25 08:41 by M86 (Claude Fable 5.2)
"""M86: do the sheets of the e-divisor (the boundary family of the chart B_s, 20 points over F_P(t)) that leave B_s
at t = t0 arrive at the bad corner points of a corner chart (u~: UNIT = utT; v~: UNIT = vtT)?
Modulo P, in the chart B_s (variables a2, a3, sig, m; n = 0), over the field F_P(t) (Singular, t a parameter):
  1. G = std of J_1(B_s) = rows at n = 0; vdim (20).
  2. the inverse w of a2 (utT) or of a3 (vtT) exists on all 20 points (vdim unchanged with w*a - 1);
  3. for each function f of the list below (they are the coordinates of the corner chart that are invariant under its
     deck group, restricted to the divisor U = 0): the minimal polynomial Phi_f(t, X) of f over F_P(t), primitive in
     F_P[t][X]; its leading coefficient at t0 (non-zero: f is integral at every place over t0); the factorisation
     of Phi_f(t0, X).
     utT: T^2 = w = 1/a2,  V = a3*w^2,  R = sig*w,  Q^2 = m^2*w.
     vtT: T^4 = w = 1/a3,  Up^2 = a2^2*w,  R^2 = sig^2*w,  Q^4 = m^4*w,  Up*Q^2 = a2*m^2*w.
  4. in the fibre over t0 (F_P): the minimal polynomial of the last function on the points of the fibre with w != 0
     (the points that stay in B_s).
What it proves is said in swarm/M86/theorem.md Sec. 3 (Lemma S).
usage: sheet.py P UNIT t0 [timeout]"""
import sys, time, os
sys.path.insert(0, 'swarm/M86/work')
from lib86 import spec, load_rows, rowstr_s, res, sing, emit, mono
from chartlib import toric_setup, toric_transform
P = int(sys.argv[1]); unit = sys.argv[2]; a = sys.argv[3]; t0 = res(a, P); tmo = float(sys.argv[4]) if len(sys.argv) > 4 else 800
V, bd, A = toric_setup(spec('Bs')); assert V == ['a2', 'a3', 'sig', 'n', 'm'] and bd == ['n']
rows = toric_transform(load_rows(P), V, bd, A, 1, bd)        # terms divisible by n dropped: the rows at n = 0
aff = ['a2', 'a3', 'sig', 'm']; ia = [V.index(x) for x in aff]
def rstr(r, tfix=None):
    d = {}
    for key, c in r.items():
        assert key[1 + V.index('n')] == 0
        e = tuple(key[1 + i] for i in ia)
        if tfix is None: k2 = (key[0],) + e; v = c
        else: k2 = (0,) + e; v = c * pow(tfix, key[0], P)
        d[k2] = (d.get(k2, 0) + v) % P
    return '+'.join('%d%s' % (c, mono(['t'] + aff, k)) for k, c in d.items() if c) or '0'
if unit == 'utT':
    inv = 'a2'; F = [('T^2', 'w'), ('V', 'a3*w^2'), ('R', 'sig*w'), ('Q^2', 'm^2*w')]
elif unit == 'vtT':
    inv = 'a3'; F = [('T^4', 'w'), ('Up^2', 'a2^2*w'), ('R^2', 'sig^2*w'), ('Q^4', 'm^4*w'), ('Up*Q^2', 'a2*m^2*w')]
else:
    raise SystemExit('UNIT = utT or vtT')
gens = ',\n'.join(rstr(r) for r in rows if r)
head = 'ring r0 = (%d, t), (a2, a3, sig, m), dp;\noption(redSB);\nideal J = %s;\nideal G = std(J);\n' % (P, gens)
def run_f(i):
    """one Singular run per function (they run in parallel on the lane's cores; each needs about 0.1 GB)"""
    nm, f = F[i]
    code = head + emit('G', 'string(size(G)) + " " + string(dim(G)) + " " + string(vdim(G))')
    code += 'ring r1 = (%d, t), (a2, a3, sig, m, w, X), dp;\nideal G = imap(r0, G);\nideal Gw = std(G + ideal(w*%s - 1, X));\n' % (P, inv) + emit('Gw', 'string(dim(Gw)) + " " + string(vdim(Gw))')
    code += ('ideal I = G + ideal(w*%s - 1, X - (%s));\nideal E = eliminate(I, a2*a3*sig*m*w);\npoly ph = cleardenom(E[1]);\n' % (inv, f) + emit('n', 'size(E)')
             + 'ring r2 = %d, (t, X), dp;\npoly ph = imap(r1, ph);\nmatrix cf = coef(ph, X);\npoly top = cf[2, 1];\n' % P
             + emit('degX', 'deg(subst(ph, t, 1))') + emit('degt', 'deg(subst(ph, X, 1))') + emit('top', 'subst(top, t, %d)' % t0)
             + 'poly fb = subst(ph, t, %d);\n' % t0 + emit('fib', 'factorize(fb)') + emit('phi_sha', 'size(ph)'))
    return sing(code, timeout=tmo, max_rss_gb=1.5, log='swarm/M86/scratch/sheet_%s_%d_f%d.log' % (unit, P, i))
def run_fibre():
    gens0 = ',\n'.join(rstr(r, t0) for r in rows if r)
    code = ('ring r3 = %d, (a2, a3, sig, m, w, X), dp;\nideal J0 = %s;\nideal K0 = std(J0 + ideal(w*%s - 1, X));\n' % (P, gens0, inv) + emit('K0', 'string(dim(K0)) + " " + string(vdim(K0))')
            + 'ideal K00 = std(J0 + ideal(%s, w, X));\n' % inv + emit('K00', 'string(dim(K00)) + " " + string(vdim(K00))')
            + 'ideal Kall = std(J0 + ideal(w, X));\n' + emit('Kall', 'string(dim(Kall)) + " " + string(vdim(Kall))'))
    for i, (nm, f) in enumerate(F):
        code += 'ideal I%d = J0 + ideal(w*%s - 1, X - (%s));\nideal E%d = eliminate(I%d, a2*a3*sig*m*w);\n' % (i, inv, f, i, i) + emit('ord%d' % i, 'factorize(E%d[1])' % i)
    return sing(code, timeout=tmo, max_rss_gb=1.5)
from concurrent.futures import ThreadPoolExecutor
t1 = time.time()
with ThreadPoolExecutor(4) as ex:      # at most four Singular runs at a time (the lane's four cores)
    futs = [ex.submit(run_f, i) for i in range(len(F))]; res_ = [f.result() for f in futs]
rf = run_fibre()
print('== sheet.py: p = %d, chart B_s over F_p(t), functions of the corner chart %s, t0 = %s (%d); Singular %s, %.0f s (4 runs in parallel), all ok: %s' % (P, unit, a, t0, rf.version, time.time() - t1, all(r.ok for r in res_) and rf.ok), flush=True)
bad = False
for i, (nm, f) in enumerate(F):
    r = res_[i]
    if not r.ok:
        print('   %-7s = %-10s: no answer (unfinished): %s; values so far %s' % (nm, f, r.reason, {k: v[:60] for k, v in r.raw_values.items()})); bad = True; continue
    v = r.values
    if i == 0: print('   J_1(B_s) over F_p(t): elements, dim, vdim = %s;  with the inverse w of %s: dim, vdim = %s' % (v['G'], inv, v['Gw']))
    print('   %-7s = %-10s: minimal polynomial Phi(t, X): degree %s in X, %s in t, %s terms (elimination ideal: %s generator); top coefficient at t0: %s  [non-zero: integral at every place over t0]; %.0f s' % (nm, f, v['degX'], v['degt'], v['phi_sha'], v['n'], v['top'], r.seconds))
    print('             Phi(t0, X) factors (factors, then multiplicities): %s' % v['fib'].replace('\n', ' ')[:900])
if not rf.ok:
    print('   fibre run: no answer (unfinished): %s' % rf.reason); bad = True
else:
    v = rf.values
    print('   fibre over t0: J_1(B_s)(t0): dim, vdim = %s; its points with %s != 0: dim, vdim = %s; with %s = 0: dim, vdim = %s (-1 0: none)' % (v['Kall'], inv, v['K0'], inv, v['K00']))
    for i, (nm, f) in enumerate(F):
        print('      %-7s on the points of the fibre with %s != 0: minimal polynomial factors: %s' % (nm, inv, v['ord%d' % i].replace('\n', ' ')[:900]))
sys.exit(3 if bad else 0)
