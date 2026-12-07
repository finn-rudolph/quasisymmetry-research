"""M161 brief writer, first test (floating point, exploration): the second-order necessary condition for a level-4
identity  Df + sum_j lam_j D^j R_0 = w |a'|^2  (w > 0) at real helices with an unobservable centre mode.

Why (derivation in swarm/M161/BRIEF_NOTES.md): integrating by parts, any such identity has the form
Df + Lam R_0 = w g, g = Da * D(a + dl t) (= |Da|^2 on real points).  At a real helix P0 (D(P0) = 0, R_0(P0) = 0) whose
linearisation J (invertible) has a centre pair +-i nu with eigenvector V, dR_0 . V = 0, the Taylor expansion of the
identity to second order, averaged along x1(s) = Re(V e^{i nu s}), gives
      Lam(P0) * beta = w(P0) <g2(x1)>,
      beta = 1/2 <R0''(x1,x1)> - 1/2 dR0 . J^{-1} <D''(x1,x1)>,   <g2(x1)> = <|dDa . x1|^2> > 0.
So beta = 0 at one such helix means: no identity of this form at those constants, of any degree.
beta is the harmonic-0 part of the second-order equations along the mode (M149 REVIEW, verdict 9, for all rows).

Helix family (omega = 1, as M149 work/hopf_lib.py): parameters (t, cR, cI, omF, omG, lFG, lGG); then hF, hFF, lFF,
hFFF are solved so that D(P0) = 0, R_0(P0) = 0.  Conditions for the degenerate helices: Re(lambda) = 0 for the centre
pair, dR_0 . V = 0 (complex): a 4-parameter real family.  On it we sample beta and then solve beta = 0.

Usage: swarm/sw run M161 swarm/M161/brief/helix_beta.py SEED NSTARTS
"""
import sys, time
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __import__("os").path.dirname(__file__))
import chartnum as C

OM = 1.0
DL = -2j * OM
S = C.symbolic()


def lin_solve(poly, consts, name, z):
    """Value of constant `name` making the symbolic poly vanish at chart point z (poly affine in it)."""
    c0 = dict(consts); c0[name] = 0
    c1 = dict(consts); c1[name] = 1
    f0 = C.P.collapse(poly, c0)(z); f1 = C.P.collapse(poly, c1)(z)
    return -f0 / (f1 - f0)


def helix(par):
    t, cR, cI, omF, omG, lFG, lGG = par
    c = cR + 1j * cI
    tau = OM * t - 2 * cI
    X0 = np.array([t, cR, cI, 2 * cR, 0.0, 2 * tau, 0.0])
    z = C.chart_point(X0, OM)
    a = z[3]
    consts = dict.fromkeys(C.CONST, 0.0)
    consts.update(dl=DL, omF=omF, omG=omG, lFG=lFG, lGG=lGG, hF=a * a + 2 * DL * t * c)
    consts["hFF"] = lin_solve(S["field"][4], consts, "hFF", z)
    consts["lFF"] = lin_solve(S["field"][6], consts, "lFF", z)
    consts["hFFF"] = lin_solve(S["rows"]["R0_Xi"], consts, "hFFF", z)
    imag = max(abs(np.imag(consts[k])) for k in ("hF", "hFF", "lFF", "hFFF"))
    for k in ("hF", "hFF", "lFF", "hFFF"):
        consts[k] = complex(np.real(consts[k]))
    M = C.Model(consts, OM)
    return M, X0, consts, imag


def analyse(par, need_beta=False):
    M, X0, consts, imag = helix(par)
    Fv, cons = M.field(X0)
    J = M.jac(X0)
    ev, vec = np.linalg.eig(J)
    cand = [k for k in range(7) if ev[k].imag > 1e-3]
    if not cand:
        return None
    k = min(cand, key=lambda k: abs(ev[k].real))
    V = vec[:, k] / np.linalg.norm(vec[:, k])
    gR = M.R0grad(X0)
    alpha = (gR @ V) / np.linalg.norm(gR)
    out = dict(lam=ev[k], alpha=alpha, ev=ev, J=J, V=V, X0=X0, consts=consts, M=M,
               stat=np.abs(Fv).max(), cons=cons, imag=imag, R0=abs(M.R0val(X0)), gRimag=np.abs(gR.imag).max())
    if need_beta:
        H = M.hessians(X0)                                   # (7,7,7) real
        HR = M.R0hess(X0)
        avgF = 0.5 * np.real(np.einsum("ijk,j,k->i", H, V, np.conj(V)))       # <D''(x1,x1)>
        avgR = 0.5 * np.real(V @ HR @ np.conj(V))                               # <R0''(x1,x1)>
        y = np.linalg.solve(J, avgF)
        termR = 0.5 * avgR
        termF = 0.5 * np.real(gR @ y)
        beta = termR - termF
        ell = M.Dagrad(X0)
        g2 = 0.25 * (abs(ell @ V) ** 2 + abs(ell @ np.conj(V)) ** 2)
        out.update(beta=beta, termR=termR, termF=termF, g2=g2, scale=abs(termR) + abs(termF),
                   minev=np.abs(ev).min(), Hrimag=np.abs(HR.imag).max())
    return out


def res(par, mode):
    try:
        r = analyse(par, need_beta=(mode == "beta"))
    except Exception:
        r = None
    n = {"hopf": 1, "degen": 3, "beta": 4}[mode]
    if r is None or par[0] <= 0:
        return np.full(n, 10.0)
    v = [r["lam"].real, r["alpha"].real, r["alpha"].imag]
    if mode == "beta":
        v.append(r["beta"] / max(r["scale"], 1e-300))
    return np.array(v[:n])


def report(tag, par, r):
    c = r["consts"]
    print(f"--- {tag}: par (t,cR,cI,omF,omG,lFG,lGG) = {np.array2string(np.asarray(par), precision=10, separator=', ')}")
    print(f"    hF={c['hF'].real:.8f} hFF={c['hFF'].real:.6f} lFF={c['lFF'].real:.6f} hFFF={c['hFFF'].real:.6f} "
          f"(imag parts of solved constants <= {r['imag']:.1e})")
    print(f"    |D(P0)|={r['stat']:.1e}  real-structure defect {r['cons']:.1e}  |R0(P0)|={r['R0']:.1e}  "
          f"Im dR0 {r['gRimag']:.1e}  Im R0'' {r.get('Hrimag', 0):.1e}")
    print(f"    eigenvalues of J: {np.array2string(np.sort_complex(r['ev']), precision=5)}  (min |ev| {r['minev']:.3f})")
    print(f"    centre pair nu={r['lam'].imag:.8f} (Re {r['lam'].real:.1e}); |dR0.V|/|dR0| = {abs(r['alpha']):.1e}")
    print(f"    beta={r['beta']:.6e}  (terms: R0'' part {r['termR']:.4e}, J^-1 D'' part {r['termF']:.4e}; "
          f"beta/scale={r['beta'] / r['scale']:.3e});  <g2>={r['g2']:.4e};  Lam(P0) = <g2>/beta = {r['g2'] / r['beta']:.4e}",
          flush=True)


def main():
    seed, nst = int(sys.argv[1]), int(sys.argv[2])
    rng = np.random.default_rng(seed)
    t0 = time.time()
    found = []
    for st in range(nst):
        z0 = np.array([rng.uniform(0.5, 2), rng.normal() * 0.4, rng.normal() * 0.4, *rng.normal(size=4)])
        s1 = least_squares(res, z0, args=("hopf",), xtol=1e-13, ftol=1e-13)
        s2 = least_squares(res, s1.x, args=("degen",), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=600)
        r = analyse(s2.x, need_beta=True)
        if r is None or s2.x[0] <= 0 or abs(r["lam"].real) > 1e-8 or abs(r["alpha"]) > 1e-8:
            print(f"start {st}: no degenerate helix (cost {s2.cost:.1e}) [{time.time() - t0:.0f}s]", flush=True)
            continue
        report(f"start {st}: degenerate helix", s2.x, r)
        found.append((s2.x.copy(), r["beta"], r["consts"]["hF"].real))
    print("\n== beta on the degenerate helices found (sign, hF):")
    for x, b, hF in found:
        print(f"   beta={b:+.4e}  hF={hF:+.4f}")
    # beta = 0: start from each degenerate helix and solve the four equations
    print("\n== solving beta = 0 on the family (4 equations, 7 unknowns), from each helix found")
    for i, (x, b, hF) in enumerate(found):
        s3 = least_squares(res, x, args=("beta",), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=2000)
        r = analyse(s3.x, need_beta=True)
        if r is None:
            print(f"from helix {i}: failed"); continue
        ok = abs(r["lam"].real) < 1e-9 and abs(r["alpha"]) < 1e-9 and abs(r["beta"] / r["scale"]) < 1e-9
        report(f"from helix {i}: {'beta = 0 SOLVED' if ok else 'not solved'} (cost {s3.cost:.1e})", s3.x, r)
    print(f"[done in {time.time() - t0:.0f}s]")


if __name__ == "__main__":
    main()
