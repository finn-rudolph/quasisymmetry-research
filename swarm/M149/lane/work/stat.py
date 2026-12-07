import sys; sys.path.insert(0, 'work')
import numpy as np, num
from num import CONST, ALL
np.set_printoptions(linewidth=200, precision=5, suppress=True)
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def stationary(om, t, c, omF, omG, lFG, lGG, want_neg=True):
    d = np.conj(c); tau = om*t - 2*c.imag; dl = -2j*om
    a = c + d + 1j*om*t
    P = [t, c, d, a, 2j*tau, -2j*tau, 0]
    cs = dict.fromkeys(CONST, 0.0)
    cs.update(dl=dl, omF=omF, omG=omG, lFG=lFG, lGG=lGG)
    cs["hF"] = a*a + 2*dl*t*c
    x = num.pack(P, cs)
    # hFF from D_u = 0 (linear)
    i = ALL.index("hFF"); f = num.FIELD[4]
    x[i] = -f(x) / f.grad(x)[i]
    i = ALL.index("lFF"); f = num.FIELD[6]
    x[i] = -f(x) / f.grad(x)[i]
    i = ALL.index("hFFF"); f = num.ROWS[0]
    x[i] = -f(x) / f.grad(x)[i]
    # level 5
    idx = [ALL.index(k) for k in ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")]
    G = num.rowgrads(x)[1:, idx]; r = num.rows(x)[1:]
    Mr = np.vstack([G.real, G.imag]); rr = np.concatenate([r.real, r.imag])
    sol, res, rk, sv = np.linalg.lstsq(Mr, -rr, rcond=1e-10)
    x[idx] = sol
    return x, tau, rk, sv
for trial in range(6):
    om = rng.uniform(0.3, 2); t = rng.uniform(0.3, 2)
    c = complex(rng.normal(), rng.normal()) * 0.3
    x, tau, rk, sv = stationary(om, t, c, *rng.normal(size=4))
    hF = x[ALL.index("hF")]
    print(f"om={om:.3f} t={t:.3f} c={c:.3f} tau={tau:.3f} hF={hF:.4f}  |D|={abs(num.Dvec(x)).max():.1e} |rows|={abs(num.rows(x)).max():.1e} rank5={rk}")
    print("   imag parts of constants:", abs(x[7:].imag[1:]).max())
    J = num.Jac(x)
    ev = np.linalg.eigvals(J)
    print("   eig J:", np.sort_complex(ev))
    G = num.rowgrads(x)[:, :7]
    # Krylov: rows dR_i J^k
    K = []; M = G.copy()
    for k in range(7):
        K.append(M); M = M @ J
    for nrows, lab in ((1, "R0"), (8, "all")):
        Kr = np.vstack([Kk[:nrows] for Kk in K])
        s = np.linalg.svd(Kr, compute_uv=False)
        print(f"   Krylov({lab}) singular values:", s / s[0])
