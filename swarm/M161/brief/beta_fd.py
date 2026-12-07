"""M161 brief writer: independent recomputation of beta by finite differences of the real field and of R_0 along the
mode (no analytic Hessians, no L-transform of Hessians), at the zero of beta and at the two bracketing points
(eps = +-0.03) of helix_bracket.py.  beta = <1/2 R0''(x1,x1)> - dR0 . J^-1 <1/2 D''(x1,x1)>, x1(s) = Re(V e^{is}).
Usage: swarm/sw run M161 swarm/M161/brief/beta_fd.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import helix_beta as HB
import helix_walk as W
import helix_zero as Z
import chartnum as C

z0 = np.array([1.5940950059, -1.4556631848, -1.2126094255, 5.3265814156, -8.572711979, 1.2144280255, -1.5558272885])
z, ok = Z.damped_newton(z0, "beta", tol=1e-13)


def beta_fd(p, h=1e-4, ns=8):
    M, X0, consts, imag = HB.helix(p)
    J = M.jac(X0)
    ev, vec = np.linalg.eig(J)
    k = min([k for k in range(7) if ev[k].imag > 1e-3], key=lambda k: abs(ev[k].real))
    V = vec[:, k] / np.linalg.norm(vec[:, k])
    F = lambda X: M.field(X)[0]
    R = lambda X: M.R0val(X).real
    gR = np.array([(R(X0 + 1e-6 * e) - R(X0 - 1e-6 * e)) / 2e-6 for e in np.eye(7)])
    aF = np.zeros(7); aR = 0.0
    for s in np.arange(ns) * 2 * np.pi / ns:
        x = np.real(V * np.exp(1j * s))
        aF += (F(X0 + h * x) + F(X0 - h * x) - 2 * F(X0)) / h ** 2 / ns
        aR += (R(X0 + h * x) + R(X0 - h * x) - 2 * R(X0)) / h ** 2 / ns
    termR = 0.5 * aR
    termF = 0.5 * gR @ np.linalg.solve(J, aF)
    return termR - termF, abs(termR) + abs(termF), gR @ V / np.linalg.norm(gR)


Tg = W.tangent(z)
gb = np.zeros(4)
b0 = HB.analyse(z, True); b0 = b0["beta"] / b0["scale"]
for k in range(4):
    q, _ = W.newton(z + 1e-5 * Tg[:, k], "degen"); r = HB.analyse(q, True)
    gb[k] = (r["beta"] / r["scale"] - b0) / 1e-5
d = Tg @ gb; d /= np.linalg.norm(d)
for lab, p in (("zero", z), ("+0.03", W.newton(z + 0.03 * d, "degen")[0]), ("-0.03", W.newton(z - 0.03 * d, "degen")[0])):
    r = HB.analyse(p, True)
    bf, sc, al = beta_fd(p)
    print(f"{lab}: analytic beta/scale={r['beta'] / r['scale']:+.4e}   finite-difference beta/scale={bf / sc:+.4e} "
          f"(h=1e-4; |dR0.V| by FD {abs(al):.1e});  hF={r['consts']['hF'].real:+.6f}", flush=True)
