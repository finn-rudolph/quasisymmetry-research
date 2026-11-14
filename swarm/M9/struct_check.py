"""Is "chart stage N >= 9 => J in Z with kernel vector v = d_s(E,F)" structural?  (1) random points of the stage-N
solution manifold near an M2 solution (step along the Jacobian null space, Gauss-Newton back): |M_Nm v| and the
smallest singular values; (2) the next identity at the given point (Nm = N - 3 with nt = N - 1).
usage: struct_check.py file.npy N Nm nt npts step"""
import sys, os, numpy as np, jax.numpy as jnp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m9lib import convert, load_lin, wrap, build_matrix3, vhat, scale_matrix, monos_p1
from m2lib import make_chart, closure_drop
f, N, Nm, nt, npts, step = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M2', f)
y0 = np.load(path, allow_pickle=True)
if y0.dtype.kind in 'US':
    y0 = np.array([float(v) for v in y0])
Sc = make_chart(N, gauge='s', free=False, sfix=True, es=1.0)
keep = np.ones(len(np.asarray(Sc.F(jnp.asarray(y0)))), bool); keep[closure_drop(Sc)] = False
Fr = lambda v: np.asarray(Sc.F(jnp.asarray(v)))[keep]
Jr = lambda v: np.asarray(Sc.Jf(jnp.asarray(v)))[keep]
lin_fun, keys = load_lin('lin')
dmax = {m: (Nm - 1 if m == 5 else Nm - 2) for m in range(6)}
rdeg = np.array([sum(mono) for m in range(6) for mono in monos_p1(dmax[m])])
req = np.array([m for m in range(6) for mono in monos_p1(dmax[m])])

def report(y, tag):
    A, bg, info = convert(Sc, y, nt)
    coefs = [c.a for c in lin_fun(wrap(A, bg))]
    M, cols, _ = build_matrix3(A, coefs, keys, Nm)
    v = vhat(A, bg, Nm)
    Ms, vs = scale_matrix(M, Nm, 0.3)
    sv = np.linalg.svd(Ms, compute_uv=False)
    nc = M.shape[1]
    Mv = M @ v
    top = np.max(np.abs(Mv[(req == 5) & (rdeg == dmax[5])]))
    rest = np.max(np.abs(Mv[~((req == 5) & (rdeg == dmax[5]))]))
    print(f"[{tag}] |F|={np.linalg.norm(Fr(y)):.1e} M_{Nm} {M.shape}: sv/sv0 (R=.3) last 7: " +
          " ".join(f"{x/sv[0]:.1e}" for x in sv[nc-7:]) + f" | |Mv|/(|M||v|)={np.linalg.norm(Ms @ (v*vs))/(sv[0]*np.linalg.norm(v*vs)):.1e}"
          f" max|Mv| top Raych rows {top:.1e}, other rows {rest:.1e}; |v0|={np.linalg.norm(v[[0, nc//2]]):.2f}", flush=True)

report(y0, 'given')
rng = np.random.default_rng(0)
for k in range(npts):
    J = Jr(y0)
    U, s, Vt = np.linalg.svd(J, full_matrices=True)
    r = int(np.sum(s > 1e-12 * s[0]))
    Nul = Vt[r:].T
    lowmask = Sc.degy <= 6
    d = Nul @ rng.normal(size=Nul.shape[1])
    d *= step / np.linalg.norm(d[lowmask])          # step measured on the low (<= 6) jet
    y = y0 + d
    for it in range(8):
        res = Fr(y)
        if np.linalg.norm(res) < 1e-11:
            break
        Jy = Jr(y)
        U2, s2, Vt2 = np.linalg.svd(Jy, full_matrices=False)
        rr = int(np.sum(s2 > 1e-14 * s2[0]))
        y = y - Vt2[:rr].T @ ((U2[:, :rr].T @ res) / s2[:rr])
    report(y, f'pt{k} |dlow|={np.linalg.norm((y-y0)[lowmask]):.2e} |d|={np.linalg.norm(y-y0):.1e}')
