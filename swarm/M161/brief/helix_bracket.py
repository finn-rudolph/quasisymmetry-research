"""M161 brief writer: sign change of beta across its zero on the family of degenerate level-4 helices.
From the zero found by helix_zero.py (seed 3, walk 4) and from a second zero found here by Newton from the near-zero
of walk 2: step +-eps along the family (tangent of the three 'degen' conditions) in the direction of grad beta, project
back onto the family by Newton, and print beta/scale on both sides with the residuals.  Floating point.
Usage: swarm/sw run M161 swarm/M161/brief/helix_bracket.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import helix_beta as HB
import helix_walk as W
import helix_zero as Z

ZEROS = [np.array([1.5940950059, -1.4556631848, -1.2126094255, 5.3265814156, -8.572711979, 1.2144280255, -1.5558272885]),
         np.array([1.7744460955, -1.0011514474, -0.2571376545, 1.497319052, -4.8058008144, 0.0407815966, 0.0611971498])]


def brel(p):
    r = HB.analyse(p, need_beta=True)
    return r["beta"] / r["scale"], r


for i, z0 in enumerate(ZEROS):
    z, ok = Z.damped_newton(z0, "beta", tol=1e-13)
    b0, r0 = brel(z)
    HB.report(f"zero {i} (Newton converged: {ok})", z, r0)
    Tg = W.tangent(z)                                   # 7 x 4
    gb = np.zeros(4)
    for k in range(4):
        q, okq = W.newton(z + 1e-5 * Tg[:, k], "degen")
        gb[k] = (brel(q)[0] - b0) / 1e-5
    d = Tg @ gb; d /= np.linalg.norm(d)
    print(f"    |grad of beta/scale along the family| = {np.linalg.norm(gb):.3e}")
    for eps in (0.003, 0.01, 0.03):
        out = []
        for sgn in (+1, -1):
            q, okq = W.newton(z + sgn * eps * d, "degen")
            b, r = brel(q)
            out.append(f"{'+' if sgn > 0 else '-'}eps: beta/scale={b:+.3e} (projected {okq}, |Re lam|={abs(r['lam'].real):.1e}, "
                       f"|dR0.V|/|dR0|={abs(r['alpha']):.1e}, hF={r['consts']['hF'].real:+.4f}, <g2>={r['g2']:.3e}, "
                       f"centre eigenvalues {int(np.sum(np.abs(r['ev'].real) < 1e-6))})")
        print(f"    eps={eps}:\n      " + "\n      ".join(out), flush=True)
