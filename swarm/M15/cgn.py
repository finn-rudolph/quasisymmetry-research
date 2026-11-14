"""Structured constrained Gauss-Newton on Z_10 (stage 10 exact) for the level-11 equations (m15lib.structure).
usage: cgn.py start.npy Nstart rho_start tag [rho=0.5] [free=0] [its=40] [tr=0.05] [freein=0]
obj = min over the fiber (high levels in null M10, level-11 unknowns) of |level-11 equations| at fixed 6-jet.
Each iteration: exact fiber optimisation (beta = 0), Newton correction with fresh Jacobians, then a damped base step
(trust radius tr on the 6-jet change), corrected the same way.  Saves runs/cgn_<tag>.npy (stage-11 layout at rho)."""
import sys, os, time, numpy as np
from m15lib import mk, load_vec, rescale, Stage, Blocks, structure, correct_fresh, base_step, coef_by_deg, tr_beta
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
f0, N0, rho0, tag = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
kw = dict(a.split('=') for a in sys.argv[5:] if '=' in a)
rho, free, its, tr = float(kw.get('rho', 0.5)), kw.get('free', '0') == '1', int(kw.get('its', 40)), float(kw.get('tr', 0.05))
nb = 8 if free else 6
C0, Xe0 = float(kw.get('C0', 0.7)), float(kw.get('Xe0', 1.0))
So = mk(N0, rho0, free=kw.get('freein', '0') == '1', C0=C0, Xe0=Xe0)
S = mk(11, rho, free=free, C0=C0, Xe0=Xe0); S.chunk = 64
y = rescale(So, load_vec(f0), S)
St = Stage(S); Bk = Blocks(St)
t0 = time.time()
y0 = y.copy()
D = structure(Bk, y, base_dim=nb)
g = D['gaps']
print(f"[{tag}] start rho={rho} free={free} |c|={np.hypot(*map(np.linalg.norm, (D['c_lo'], D['c_hi']))):.1e} |f|={np.linalg.norm(D['f']):.3e} "
      f"obj={D['obj']:.5e}; gaps: low rank {g['lo'][0]} ({g['lo'][1]:.1f} dec), M10 rank {g['m10'][0]} ({g['m10'][1]:.1f} dec, "
      f"s_k/s_1 {g['m10'][2]:.1e}), conditions {g['cond'][0]} (s_46 {g['cond'][2]:.1e}), Af rank {g['f'][0]} ({g['f'][1]:.1f} dec); "
      f"dim T6 {D['T6'].shape[1]}", flush=True)
for it in range(its):
    # exact fiber optimisation at fixed 6-jet, then fresh correction
    yf = base_step(Bk, y, D, np.zeros(nb))
    yf, ncf, Df = correct_fresh(Bk, yf, nb)
    if ncf < 1e-9 and Df['obj'] <= D['obj'] * 1.0001:
        y, D = yf, Df
    ua, sa, vat = np.linalg.svd(D['Abt'], full_matrices=False)
    bt = D['bt']
    ok = False
    for _ in range(6):
        beta, lam = tr_beta(D['Abt'], bt, D['B6'], tr)
        d6 = np.linalg.norm(D['B6'] @ beta)
        yt, nc, Dt = correct_fresh(Bk, base_step(Bk, y, D, beta), nb)
        if Dt['obj'] < D['obj'] and nc < 1e-9:
            ok = True
            break
        tr /= 4
    lin = np.linalg.norm(bt + D['Abt'] @ beta)
    print(f"[{tag}] it {it}: obj={D['obj']:.6e} -> {Dt['obj']:.6e} (lin {lin:.3e}, full GN {np.linalg.norm(bt - ua @ (ua.T @ bt)):.3e}) ok={ok} "
          f"lam/sa0^2={lam/sa[0]**2:.1e} |d6|={d6:.2e} tr={tr:.1e} |y6-y6_0|={np.linalg.norm((yt if ok else y)[Bk.cL]-y0[Bk.cL]):.2e} "
          f"sa={sa[0]:.1e}..{sa[-1]:.1e} |c|={nc:.1e} s46={Dt['gaps']['cond'][2]:.1e} t={time.time()-t0:.0f}s", flush=True)
    if ok:
        y, D = yt, Dt
        if d6 > 0.7 * tr:
            tr *= 2
    elif tr < 1e-8:
        break
    np.save(os.path.join(OUT, f'cgn_{tag}.npy'), y)
print(f"[{tag}] end: obj={D['obj']:.6e} s46={D['gaps']['cond'][2]:.1e}; coef max by degree " +
      " ".join(f"{x:.1e}" for x in coef_by_deg(S, y)), flush=True)
