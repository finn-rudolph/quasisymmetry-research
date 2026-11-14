"""High-precision refinement of a chart jet solution: residual in mpmath (object arrays mirroring PAlg and
Chart.residual of swarm/L5/chart_jets.py), steps from the float64 Jacobian pseudo-inverse (iterative refinement).
Linear convergence with a small factor; if |F| falls to ~10^-(dps-10), an exact solution of the truncated system
lies within ~|first step| of the float64 point (the steps form a convergent series).
Usage: mpcheck.py N file.npy gauge [free] [sfix] [es=..] [dps=..] [its=..]"""
import sys, time, numpy as np, jax.numpy as jnp
import mpmath as mp
from m2lib import make_chart

N, f, g = int(sys.argv[1]), sys.argv[2], sys.argv[3]
free, sfix = 'free' in sys.argv, 'sfix' in sys.argv
es = next((float(a[3:]) for a in sys.argv if a.startswith('es=')), None)
dps = next((int(a[4:]) for a in sys.argv if a.startswith('dps=')), 50)
its = next((int(a[4:]) for a in sys.argv if a.startswith('its=')), 8)
mp.mp.dps = dps
S = make_chart(N, gauge=g, free=free, sfix=sfix, es=es)
A = S.A
n = A.n
Z = lambda: np.array([mp.mpf(0)] * n, dtype=object)
dfac = [np.array([mp.mpf(int(round(v))) for v in A.dfac[ax]], dtype=object) for ax in range(3)]


def mul(a, b):
    out = Z()
    np.add.at(out, A.K, a[A.I] * b[A.J])
    return out


def const(c):
    out = Z(); out[0] = mp.mpf(c); return out


def d(a, ax):
    out = Z(); out[A.dtgt[ax]] = a[A.dsrc[ax]] * dfac[ax]; return out


def inv(a):
    b = const(1 / a[0])
    for _ in range(int(np.ceil(np.log2(N + 1))) + 1):
        b = mul(b, const(2) - mul(a, b))
    return b


dot = lambda P, Q: mul(P[0], Q[0]) + mul(P[1], Q[1]) + mul(P[2], Q[2])
cross = lambda P, Q: [mul(P[1], Q[2]) - mul(P[2], Q[1]), mul(P[2], Q[0]) - mul(P[0], Q[2]), mul(P[0], Q[1]) - mul(P[1], Q[0])]


def unpack(y):
    o = S.off
    X = []
    for k in range(3):
        v = Z(); v[S.xfree[k]] = y[o[k]:o[k + 1]]; X.append(v)
    if S.fix_Xe is not None:
        X[2][S.ie] = mp.mpf(S.fix_Xe)
    beta = Z(); beta[S.bfree] = y[o[3]:o[4]]
    C = Z(); C[S.cfree] = y[o[4]:o[5]]
    if S.fix_C is not None:
        C[0] = mp.mpf(S.fix_C)
    D = Z(); D[S.pfree] = y[o[5]:o[6]]
    return X, beta, C, D


def residual(y):
    X, beta, C, D = unpack(y)
    Xq = [[d(X[k], i) for k in range(3)] for i in range(3)]
    Xp, Xb, Xe = Xq
    Delta = dot(Xp, cross(Xb, Xe))
    Gbe, Gee = dot(Xb, Xe), dot(Xe, Xe)
    mu = inv(mul(beta, Delta))
    nu = mul(mul(beta, mul(C, Delta) - Gbe), inv(Gee))
    B = [mul(beta, Xb[k]) + mul(nu, Xe[k]) for k in range(3)]
    Ai = [dot(B, Xq[i]) for i in range(3)]
    bser = const(1); bser[A.index[(0, 1, 0)]] = mp.mpf(1)
    eser = const(1); eser[A.index[(0, 0, 1)]] = mp.mpf(1)
    R1 = dot(B, B) - bser
    cr = cross(Xb, Xe)
    R2 = dot(cr, cr) - mul(eser, mul(Delta, Delta))
    Fij = lambda i, j: d(Ai[j], i) - d(Ai[i], j)
    R3pb = Fij(0, 1) + inv(beta) + mul(mul(Delta, D), nu)
    R3pe = Fij(0, 2) - mul(mul(Delta, D), beta)
    R3be = Fij(1, 2)
    if S.gauge == 's':
        R2 = mu - const(1)
    parts = [R1[:S.n1]] + ([R2[:S.n1]] if S.use_R2 else []) + [R3pb[:S.n2], R3pe[:S.n2], R3be[:S.n2]]
    assert not S.extra
    if S.fix_es is not None:
        iD = inv(Delta)
        ee = mul(dot(cr, cr), mul(iD, iD))
        parts.append(np.array([d(ee, 2)[0] - mp.mpf(S.fix_es)], dtype=object))
    return np.concatenate(parts)


y64 = np.load(f)
t0 = time.time()
Fm = residual(np.array([mp.mpf(float(v)) for v in y64], dtype=object))
F64 = np.asarray(S.F(jnp.asarray(y64)))
print(f"N={N} gauge={g}: mp residual {float(mp.sqrt(sum(v * v for v in Fm))):.3e} vs float64 {np.linalg.norm(F64):.3e}; "
      f"max |mp - f64| {max(abs(float(a) - b) for a, b in zip(Fm, F64)):.1e}; t={time.time()-t0:.1f}s", flush=True)
J = np.asarray(S.Jf(jnp.asarray(y64)))
U, sv, Vt = np.linalg.svd(J, full_matrices=False)
r = int(np.sum(sv > 1e-11 * sv[0]))
RK = next((int(a[5:]) for a in sys.argv if a.startswith('rank=')), None)
print("   singular values around the threshold: " + " ".join(f"{v:.1e}" for v in sv[max(r - 4, 0):r + 8]), flush=True)
if RK is not None:
    r = RK
print(f"   float64 Jacobian: rank {r} of {J.shape}, s_min {sv[r-1]:.2e}, next {sv[r] if r < len(sv) else 0:.1e}", flush=True)
x = np.array([mp.mpf(float(v)) for v in y64], dtype=object)
steps = []
for it in range(its):
    Fm = residual(x)
    nF = mp.sqrt(sum(v * v for v in Fm))
    Fs = np.array([float(v / nF) for v in Fm]) if nF > 0 else np.zeros(len(Fm))
    dl = -Vt[:r].T @ ((U[:, :r].T @ Fs) / sv[:r])
    step = np.array([mp.mpf(float(v)) * nF for v in dl], dtype=object)
    sn = mp.sqrt(sum(v * v for v in step))
    steps.append(float(sn))
    print(f"   it {it}: |F| = {mp.nstr(nF, 5)}  |step| = {mp.nstr(sn, 5)}  t={time.time()-t0:.0f}s", flush=True)
    if nF < mp.mpf(10) ** (-(dps - 8)):
        break
    x = x + step
print(f"   total displacement bound sum|step| = {sum(steps):.3e}", flush=True)
np.save(f.replace('.npy', '_mp.npy'), np.array([mp.nstr(v, dps) for v in x]))
