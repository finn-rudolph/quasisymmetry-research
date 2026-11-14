"""Second-order obstruction at a bifurcation seed (z0, v) of P_N at mode n:
R(z0 + eps z1 + eps^2 z2) = eps J z1 + eps^2 (R''[z1,z1]/2 + J z2) + O(eps^3),  z1 = v + b d  (d: dangling kernel
at mode n, b free), z2 free in harmonics 0 (axisymmetric free entries, G0 pp0 frozen) and 2 (mode 2n geometry).
Reports  Q(base) = min |R''[z1,z1]/2 + J z2|  (P2's residual norm), split by harmonic and order.
usage: quad.py seed.pkl"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from naetools import load_axi, Modes
fn = sys.argv[1]
raw = pickle.load(open(fn, 'rb')); N, n = raw['N'], raw['n']
pa, p0 = load_axi(raw['z0'], N)
za = np.array(pa.pack(p0))
M1 = Modes(pa, N, n, 1)
ic, is_ = M1.axis_index(1, 0, 1), M1.axis_index(1, 0, 2)
geo1 = np.array([i for i in M1.geo(1) if i not in (ic, is_)])
v1 = np.zeros(len(M1.zq0)); v1[geo1] = raw['v']; v1[ic] = 1.0
z1b = np.array(M1.embed(jnp.array(za)))
J1 = M1.jac(z1b)
print("check: |J_n v| = %.2e" % np.linalg.norm(J1 @ v1))
s = np.linalg.svd(J1[:, M1.geo(1)], compute_uv=False)
print("mode-n geometry s.v. (smallest 6): %s" % " ".join("%.1e" % x for x in s[-6:]))
# kernel of J_n: basis
U, s, Vt = np.linalg.svd(J1[:, M1.geo(1)])
ker = Vt[s < 1e-10 * s[0]] if len(s) == Vt.shape[0] else None
nk = int(np.sum(s < 1e-10 * s[0])) + (Vt.shape[0] - len(s))
K = Vt[-nk:].T                                   # columns: kernel basis in geo(1) coordinates
ax = [list(M1.geo(1)).index(i) for i in range(len(M1.zq0)) if i in M1.geo(1) and i in [M1.axis_index(1, c, p) for c in range(3) for p in (1, 2)]]
print("kernel dim (real) %d; axis parts of kernel basis: %s" % (nk, np.round(np.linalg.norm(K[ax], axis=0), 3)))
# map to the two-harmonic problem
M = Modes(pa, N, n, 2)
def lift(vec1, j=1):
    """move a harmonic-1 vector of M1 into harmonic j of M"""
    out = np.zeros(len(M.zq0))
    g1, gj = M1.geo(1, 1), M.geo(j, 1); out[gj] = vec1[g1]
    g1, gj = M1.geo(1, 2), M.geo(j, 2); out[gj] = vec1[g1]
    return out
zb = np.array(M.embed(jnp.array(za)))
V = lift(v1)
print("check base residual %.1e, |J V| %.1e" % (np.linalg.norm(np.array(M.res(zb))), np.linalg.norm(M.jac(zb) @ V)))
Hvv = M.hess_vv(zb, V)
J, Hv = M.jac_cs(zb, V)
# first-order freedom: kernel vectors with ALL axis coefficients zero (dangling), and separately the
# phase-rotated copy of v (radial cos axis coeff 0); v itself is excluded (it would rescale eps).
axall = [M1.axis_index(1, c, p) for c in range(3) for p in (1, 2)]
g1 = list(M1.geo(1)); axpos = [g1.index(i) for i in axall]
Ua, sa, Vta = np.linalg.svd(K[axpos], full_matrices=True)
rk = int(np.sum(sa > 1e-9 * max(sa[0], 1e-300)))
Kd = K @ Vta[rk:].T                               # kernel combinations with zero axis part
print("dangling dim (zero axis part) %d; axis rank of kernel %d" % (Kd.shape[1], rk))
Dk = []
for c in range(Kd.shape[1]):
    d1 = np.zeros(len(M1.zq0)); d1[M1.geo(1)] = Kd[:, c]; Dk.append(lift(d1))
Dk = np.array(Dk).T
print("R''[d,d] size: %s" % " ".join("%.1e" % np.linalg.norm(M.hess_vv(zb, Dk[:, c])) for c in range(Dk.shape[1])))
E = np.array(jax.jacfwd(M.embed)(jnp.array(za)))
cols = {'axi': J @ E, 'h2': J[:, M.geo(2)], 'dang': Hv @ Dk}
A = np.concatenate([cols['axi'], cols['h2'], cols['dang']], 1)
rhs = Hvv / 2
sol = np.linalg.lstsq(A, -rhs, rcond=1e-11)[0]
r = rhs + A @ sol
print("|R''[v,v]/2| = %.3e ;  Q = min residual coefficient of eps^2 = %.4e" % (np.linalg.norm(rhs), np.linalg.norm(r)))
for lab_, cs in (('no dangling', ['axi', 'h2']), ('no axi', ['h2', 'dang']), ('h2 only', ['h2'])):
    Ab = np.concatenate([cols[c] for c in cs], 1)
    rr = rhs + Ab @ np.linalg.lstsq(Ab, -rhs, rcond=1e-11)[0]
    print("   %-12s: %.4e" % (lab_, np.linalg.norm(rr)))
# split the optimal residual by harmonic (on M's grid: phi has nphi points over 2pi/n) and by equation-order
parts_shape = M.pr.residual_parts(M.unr(jnp.array(zb)))
off = 0; byh = np.zeros(3); byo = {}
for key in ('E1', 'E2', 'E3', 'E4', 'E5'):
    o0 = {'E1': 0, 'E2': 1, 'E3': 0, 'E4': 1, 'E5': 0}[key]
    for i, a in enumerate(parts_shape[key]):
        sz = a.size; blk = r[off:off + sz].reshape(a.shape); off += sz
        c = np.fft.rfft(blk, axis=1) / blk.shape[1]; e = np.sum(np.abs(c) ** 2, 0); e[1:] *= 2
        e = e / blk.shape[0] * (M.pr.nth * M.pr.nphi)          # undo the 1/sqrt(nth nphi) of residual()
        byh += e[:3] / (M.pr.nth * M.pr.nphi) * blk.shape[0] * 1.0
        byo[o0 + i] = byo.get(o0 + i, 0.0) + np.sum(blk ** 2)
print("Q by harmonic j=0,1,2: %s ; by order: %s" % (" ".join("%.2e" % x for x in np.sqrt(byh)), " ".join("%.1e" % np.sqrt(byo[k]) for k in sorted(byo))))
pickle.dump({'r': r, 'sol': sol, 'Q': float(np.linalg.norm(r))}, open(fn.replace('.pkl', '_quad.pkl'), 'wb'))
