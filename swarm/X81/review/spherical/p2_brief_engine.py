"""X81 referee (part S): the linearized lambda = 0 ED system of the brief (brief/ed_tangent.py, cylindrical rows,
mod p) at X19's k^2 = 1 sphere, with the mode prescribed as X17's P2 mode instead of a kernel-selected one.
P2 mode (spherical_family.md): (P, Q, W) = (r^-2 c H, 0, r^-3 (1/3 - c^2)) in (d_r, d_t, d_phi);
cylindrical components a = z R^3 / r^6, b = R (r^2 - 3 z^2) / (3 r^5), c = z^2 R^2 / r^6.
Compare the tangent projection with and without the profile unknowns mu, nu, and with the kernel mode."""
import sys, json
sys.path.insert(0, 'swarm/X81/brief')
import numpy as np
import ed_tangent as E
from ser2 import S2

def p2_mode(S, bg):
    p = S.p
    R = bg['R']; z = S.add(S.const(4), S.mono(0, 1))
    r2 = S.add(S.mul(R, R), S.mul(z, z))
    rho = S.scal(5, S.sqrt1(S.scal(pow(25, -1, p), r2)))
    ir = S.inv(rho); ir2 = S.mul(ir, ir); ir3 = S.mul(ir2, ir); ir5 = S.mul(ir3, ir2); ir6 = S.mul(ir3, ir3)
    R2 = S.mul(R, R); R3 = S.mul(R2, R)
    a = S.mul(S.mul(z, R3), ir6)
    b = S.scal(pow(3, -1, p), S.mul(S.mul(R, S.add(r2, S.scal(-3, S.mul(z, z)))), ir5))
    c = S.mul(S.mul(S.mul(z, z), R2), ir6)
    return (a, b, c)

for p in (40009, 40031):
    for K in (12, 14, 16):
        S = S2(K + 8, p)
        bg = E.background(S, 'sphere:1/1')
        bg['v0'] = p2_mode(S, bg)
        chk = E.check_seed(S, bg, K)
        M, kinds = E.build(S, bg, K, 'ed')
        for excl in ([], ['mu', 'nu']):
            keep = [j for j, kd in enumerate(kinds) if kd[0] not in excl]
            tot, pr = E.projections(M[:, keep], [kinds[j] for j in keep], p, list(range(1, K - 1)))
            print(json.dumps(dict(p=p, K=K, mode='P2', exclude=excl, seed_residual_nonzeros=chk, sol_dim=tot,
                                  image_dim_by_k0=pr)), flush=True)
