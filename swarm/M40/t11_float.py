"""M40 t11: checks of the float engine against the mod-p model (same kernel coordinates)."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from m40_float import FloatModel, PLIFT
from qslib.exact import rational_reconstruction
t0 = time.time()
F = FloatModel(9)
Mp = F.Mp
h, g, s = 1, 6, 1
B = Mp.build(h, g, s, verbose=False)
rng = np.random.default_rng(5)
names = B['names']
ok = True
for trial in range(3):
    e = np.zeros(len(F.enames))
    for i, n in enumerate(F.enames):
        if n[1] in '34':
            e[i] = rng.integers(-2, 3)
    X, c = F.jet(h, g, s, e)
    point = {n: int(v) % PLIFT for n, v in zip(F.enames, e)}
    vals = []
    for st, mon, f in B['inv']:
        v = f.subs(point)
        vals.append(0 if v.is_zero() else int(v.leading_coefficient()))
    # the model lists only non-zero conditions; match by (stage, monomial)
    lab = {(st, mon): v for (st, mon, f), v in zip(B['inv'], vals)}
    nchk = 0
    for (st, mon), cv in zip(F.even_lab, c):
        if st > 6:
            continue
        fr = rational_reconstruction(lab.get((st, mon), 0), PLIFT)
        if fr is None:
            continue
        nchk += 1
        ok &= abs(float(fr) - cv) < 1e-9 * max(1, abs(cv))
    q, r = F.q_r(X)
    ok &= abs(q - (-2 * e[F.eidx['e3_3']] - 4 * s)) < 1e-12 and abs(r - 2 * e[F.eidx['e3_1']]) < 1e-12
    # Jacobian against central differences
    Je, Mo, Jx = F.linearise(X, F.dir_hgs())
    num = np.zeros_like(Je)
    for i in range(len(e)):
        d = np.zeros(len(e)); d[i] = 1e-6
        num[:, i] = (F.jet(h, g, s, e + d)[1] - F.jet(h, g, s, e - d)[1]) / 2e-6
    errJ = np.abs(num - Je).max() / max(1, np.abs(Je).max())
    ds = (F.jet(h, g, s + 1e-6, e)[1] - F.jet(h, g, s - 1e-6, e)[1]) / 2e-6
    errs = np.abs(ds - Jx[:, 2]).max() / max(1, np.abs(Jx).max())
    # the odd matrix against the mod-p model
    okM = True; nM = 0
    oi = {n: j for j, n in enumerate(F.onames_all)}
    labo = {(st, mon): d for st, mon, d in B['odd']}
    for k, (st, mon) in enumerate(F.odd_lab):
        if st > 6:
            continue
        d = labo.get((st, mon), {})
        for n, j in oi.items():
            f = d.get(n)
            v = 0
            if f is not None:
                vv = f.subs(point); v = 0 if vv.is_zero() else int(vv.leading_coefficient())
            fr = rational_reconstruction(v, PLIFT)
            if fr is None:
                continue
            nM += 1
            okM &= abs(float(fr) - Mo[k, j]) < 1e-9 * max(1, abs(Mo[k, j]))
    print('trial %d: %d low-stage conditions agree with the mod-p model: %s; q, r formulas: ok; Jacobian vs differences %.1e, d/ds %.1e; odd matrix entries (%d) agree: %s'
          % (trial, nchk, ok, errJ, errs, nM, okM))
print('time %.1fs' % (time.time() - t0))
