"""Stage-11 (s-gauge) least-squares floors from several starting points spread over Z_10 (free slice: C0, |u0| free,
e_s(0) = 1), in coordinates rescaled by rho (PAlg(N, rho): coefficients of (xi/rho)^m, balanced magnitudes).
Start k: random walk on Z_10 (null-space predictor of the identity-free stage-10 Jacobian, Gauss-Newton corrector),
then pad to stage 11, high levels (> 6) by least squares, then Levenberg-Marquardt on the identity-free stage-11 system.
usage: f11_multistart.py nstart nwalk step its rho seed"""
import sys, os, time, numpy as np, jax.numpy as jnp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "M2"))
from m2lib import sfix_chart, closure_drop, stage_conditions, proj_res
nstart, nwalk, step, its, rho, seed = (int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]),
                                       float(sys.argv[5]), int(sys.argv[6]))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
os.makedirs(OUT, exist_ok=True)
M2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M2')
z = np.array([float(v) for v in np.load(os.path.join(M2, 'fh_fs10_N10_mp.npy'), allow_pickle=True)])
S10f = sfix_chart(10, fix_Xe=1.0, fix_C=0.7, fix_es=1.0)          # M2's layout (rho = 1, fixed slice)


def rescale(Sa, ya, Sb):
    """Series of chart Sa (rho_a) -> layout of chart Sb (rho_b, possibly free / other N): coefficient * (rho_b/rho_a)^|m|."""
    Xa, ba, Ca, Da = Sa.unpack(jnp.asarray(ya))
    r = Sb.A.rho / Sa.A.rho
    y = np.zeros(Sb.ny); o = Sb.off
    def put(ser, free):
        out = np.zeros(len(free))
        for j, i in enumerate(free):
            m = tuple(Sb.A.monos[i]); k = Sa.A.index.get(m)
            out[j] = float(ser[k]) * r ** sum(m) if k is not None else 0.0
        return out
    for k in range(3):
        y[o[k]:o[k + 1]] = put(Xa[k], Sb.xfree[k])
    y[o[3]:o[4]] = put(ba, Sb.bfree); y[o[4]:o[5]] = put(Ca, Sb.cfree); y[o[5]:o[6]] = put(Da, Sb.pfree)
    return y


S10 = sfix_chart(10, rho=rho, fix_es=1.0)        # free slice: C0, X_s(0) free
S11 = sfix_chart(11, rho=rho, fix_es=1.0)
y10 = rescale(S10f, z, S10)


def sysfun(S):
    keep = np.ones(len(np.asarray(S.F(jnp.asarray(np.zeros(S.ny) + 0.1)))), bool); keep[closure_drop(S)] = False
    return (lambda v: np.asarray(S.F(jnp.asarray(v)))[keep]), (lambda v: np.asarray(S.Jf(jnp.asarray(v)))[keep])


S10.chunk = S11.chunk = 24
F10, J10 = sysfun(S10)
F11, J11 = sysfun(S11)
low10 = S10.degy <= 6
print(f"rho={rho}: stage 10 |F|={np.linalg.norm(F10(y10)):.2e} (unknowns {S10.ny}); C0={y10[S10.off[4]]:.4f}", flush=True)


def correct(F, J, y, its=10, tol=1e-12):
    for _ in range(its):
        r = F(y)
        if np.linalg.norm(r) < tol:
            break
        U, s, Vt = np.linalg.svd(J(y), full_matrices=False)
        k = int(np.sum(s > 1e-14 * s[0]))
        y = y - Vt[:k].T @ ((U[:, :k].T @ r) / s[:k])
    return y, np.linalg.norm(F(y))


rng = np.random.default_rng(seed)
for st in range(nstart):
    t0 = time.time()
    y = y10.copy()
    ok = True
    for w in range(nwalk if st > 0 else 0):
        U, s, Vt = np.linalg.svd(J10(y), full_matrices=True)
        k = int(np.sum(s > 1e-12 * s[0]))
        d = Vt[k:].T @ rng.normal(size=Vt.shape[0] - k)
        d *= step / max(np.linalg.norm(d[low10]), 1e-30)
        yn, nr = correct(F10, J10, y + d)
        if nr > 1e-9:
            yn, nr = correct(F10, J10, y + 0.3 * d)
        if nr > 1e-9:
            print(f"[s{st}] walk step {w}: corrector failed ({nr:.1e})", flush=True); ok = nr < 1e-7; break
        y = yn
    dlow = np.linalg.norm((y - y10)[low10])
    C0 = y[S10.off[4]]
    y11 = rescale(S10, y, S11)
    c = stage_conditions(S11, y11, 6, noid=True)
    E = c['E']; yL, _ = E.split(y11)
    _, w_, _, _ = proj_res(E, yL, c['rankM'])
    y11 = np.asarray(E.embed(jnp.asarray(yL), jnp.asarray(w_)))
    r = F11(y11)
    print(f"[s{st}] start: walk |d low|={dlow:.3f}, C0={C0:.4f}, stage-11 |F|={np.linalg.norm(r):.3e}, genuine conditions on the "
          f"6-jet {c['genuine']} (stage-10 point ok: {ok}), t={time.time()-t0:.0f}s", flush=True)
    lam, yst = 1e-6, y11.copy()
    lowmask11 = S11.degy <= 6
    for it in range(its):
        Jm = J11(y11); g = Jm.T @ r; H = Jm.T @ Jm; dg = np.diag(H) + 1e-30
        while True:
            stp = -np.linalg.solve(H + lam * np.diag(dg), g)
            rn = F11(y11 + stp)
            if np.linalg.norm(rn) < np.linalg.norm(r):
                y11, r = y11 + stp, rn; lam = max(lam / 3, 1e-14); break
            lam *= 5
            if lam > 1e8:
                break
        if lam > 1e8:
            print(f"[s{st}] LM stuck at it {it}", flush=True); break
        if it % 20 == 0 or it == its - 1:
            print(f"[s{st}] it {it}: |F|={np.linalg.norm(r):.4e} |grad|={np.linalg.norm(g):.1e} lam={lam:.0e} "
                  f"|dlow|={np.linalg.norm((y11 - yst)[lowmask11]):.3f} max|y|={np.max(np.abs(y11)):.1e} t={time.time()-t0:.0f}s", flush=True)
    np.save(os.path.join(OUT, f'f11_rho{rho}_s{seed}_{st}.npy'), y11)
