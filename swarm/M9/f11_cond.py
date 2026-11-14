"""Stage-11 test at a stage-10 point (s-gauge, sfix layout): the stage-10 and stage-11 conditions on the 6-jet
(M2's exact elimination, identity-free), restricted to T pi_6(Z_10); singular values of the new conditions there,
their residual |r|, and the linear-model floor min_d |r + B d| with the step size |d|.  free=1: C0, |u0| free.
Also: the 8-jet test (rank M_6, |M_6 v|) at the point.
usage: f11_cond.py file.npy [free=0|1] [K0=6]"""
import sys, os, numpy as np, jax.numpy as jnp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'M2'))
from m2lib import make_chart, transfer, stage_conditions
from m9lib import convert, load_lin, wrap, build_matrix3, vhat, scale_matrix
f = sys.argv[1]
kw = dict(a.split('=') for a in sys.argv[2:] if '=' in a)
free, K0 = kw.get('free', '0') == '1', int(kw.get('K0', 6))
z = np.load(f, allow_pickle=True)
if z.dtype.kind in 'US':
    z = np.array([float(v) for v in z])
Sfix = make_chart(10, gauge='s', free=False, sfix=True, es=1.0)
S10 = make_chart(10, gauge='s', free=free, sfix=True, es=1.0)
z = transfer(Sfix, z, S10) if free else z
print(f"== {os.path.basename(f)} free={free}: stage-10 |F|={np.linalg.norm(np.asarray(S10.F(jnp.asarray(z)))):.2e}", flush=True)
A, bg, info = convert(Sfix, transfer(S10, z, Sfix) if free else z, 8)
lin_fun, keys = load_lin('lin')
M, cols, _ = build_matrix3(A, [c.a for c in lin_fun(wrap(A, bg))], keys, 6)
Ms, vs = scale_matrix(M, 6, 0.3); sv = np.linalg.svd(Ms, compute_uv=False); v = vhat(A, bg, 6) * vs
print(f"8-jet: sigma_162..164/sigma_1 = {sv[161]/sv[0]:.1e} {sv[162]/sv[0]:.1e} {sv[163]/sv[0]:.1e}; |M6 v|/(|M||v|) = "
      f"{np.linalg.norm(Ms @ v)/(sv[0]*np.linalg.norm(v)):.1e}; E_s(0) = {info['Es0']:.3f}, b_t(0) = {info['b_t0']:.3f}", flush=True)
c0 = stage_conditions(S10, z, K0, noid=True)
S11 = make_chart(11, gauge='s', free=free, sfix=True, es=1.0)
S11.chunk = 32
c1 = stage_conditions(S11, transfer(S10, z, S11), K0, noid=True)
T = c0['T']
u, s, vt = np.linalg.svd(c0['Jr'] @ T, full_matrices=True)
r0 = c0['genuine']
print(f"stage 10: {r0} conditions on T Z_{K0} (dim {T.shape[1]}), |r_H|={c0['rH']:.1e}, sv around the count: " +
      " ".join(f"{x:.1e}" for x in s[max(r0 - 2, 0):r0 + 2]), flush=True)
T0 = T @ vt[r0:].T
B = c1['Jr'] @ T0
ub, sb, vb = np.linalg.svd(B, full_matrices=False)
# residual of stage 11 (projection of h on coker M) in the same basis as the rows of Jr
E = c1['E']; yL, _ = E.split(transfer(S10, z, S11))
Mh, h = E.Mh(yL)
U, svM, Vt = np.linalg.svd(Mh, full_matrices=False)
rk = c1['r']
if kw.get('gaprank', '1') == '1':          # rank by the largest gap of log sv (M2's 1e-10 relative cut can fall inside a gap-free tail)
    lg = np.log10(np.maximum(svM / svM[0], 1e-30))
    cand = np.arange(len(lg))
    j = int(np.argmax(lg[cand[:-1]] - lg[cand[:-1] + 1])) if len(cand) > 1 else 0
    rk_gap = int(cand[j] + 1)
    print(f"rank of M at stage 11: 1e-10 cut {rk}, largest log-gap {rk_gap} (sv {svM[rk_gap-1]/svM[0]:.1e} | "
          f"{(svM[rk_gap]/svM[0]) if rk_gap < len(svM) else 0:.1e}); conditions {Mh.shape[0] - rk_gap}", flush=True)
    rk = rk_gap
rH = h - U[:, :rk] @ (U[:, :rk].T @ h)
d = -np.linalg.lstsq(B, rH, rcond=1e-12)[0]
print(f"stage 11: {c1['genuine']} conditions (new {c1['genuine'] - r0}) on T pi_{K0}(Z_10) (dim {T0.shape[1]}); |r_H| = {np.linalg.norm(rH):.3e}; "
      f"sv of the conditions there: " + " ".join(f"{x:.1e}" for x in sb[:T0.shape[1]]) +
      f"; linear floor |r + B d| = {np.linalg.norm(rH + B @ d):.3e} with |d| = {np.linalg.norm(d):.2e}", flush=True)

# finite-difference Jacobian of the exact projected residual P_perp(yL) h(yL) along T pi_K0(Z_10) (rank of M fixed)
def rproj(yl):
    Mx, hx = E.Mh(yl)
    Ux, sx, _ = np.linalg.svd(Mx, full_matrices=False)
    return hx - Ux[:, :rk] @ (Ux[:, :rk].T @ hx), sx[rk - 1], (sx[rk] if rk < len(sx) else 0.0)
eps = float(kw.get('eps', 1e-6))
cols_fd = []
for j in range(T0.shape[1]):
    rp, a1, a2 = rproj(yL + eps * T0[:, j])
    rm, _, _ = rproj(yL - eps * T0[:, j])
    cols_fd.append((rp - rm) / (2 * eps))
Bfd = np.array(cols_fd).T
sfd = np.linalg.svd(Bfd, compute_uv=False)
dfd = -np.linalg.lstsq(Bfd, rH, rcond=1e-12)[0]
print(f"FD Jacobian (eps={eps}): sv " + " ".join(f"{x:.1e}" for x in sfd) + f"; |Bfd - B|/|B| = {np.linalg.norm(Bfd - B)/np.linalg.norm(B):.1e}; "
      f"linear floor |r + Bfd d| = {np.linalg.norm(rH + Bfd @ dfd):.3e} with |d| = {np.linalg.norm(dfd):.2e}; rank gap of M: {svM[rk-1]:.1e} | {svM[rk] if rk < len(svM) else 0:.1e}",
      flush=True)
