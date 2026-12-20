"""M309 referee: second exporter of the disk rows on the circle at n = 0, constant data (k = 1, sigma = tau = 0).

Written from X162 disk.md section 1 (b29712d1), not from X87's Geometry or from free0.py:
  X = gamma(l) + sum_m X_m, components (N, L, T) of the Frenet frame, X_1 = (u, v, 0);
  W = (D + omega R) X;  on constant data D X_m = (T_m, 0, -N_m) (N' = -T, L' = 0, T' = N for the unit circle);
  S = (G + omega I)/b^2,  G from G_psi + omega I_psi = -p_psi <S>  (psi = q/2).
Equations (B = W/S, alpha = G dl + I dtheta + beta dpsi):
  Euler      sum_i i X_i . W_{d-i}            = q [S beta]_{d-2}       (B . X_psi = beta)
  angular    [W . R X]_d                        = [S I]_d               (B . X_theta = I)
  long.      [W . W]_d - [omega (W . R X)]_d    = [S G]_d               (B . X_l = G, X_l = W - omega R X)
  Jacobian   [det(X_u, X_v, W)]_d               = S_d                   (det(X_u, X_v, R X) = 0)
The longitudinal and Jacobian forms differ from X87's (W . X_l and det(X_u, X_v, X_l)).
Shape degree m: T_m from Euler_m (pivot m), N_m from long._m (pivot -2), L_m from Jacobian_{m-1} (pivot d_v),
plus the free f_m u^m in L.  Terminal rows: [angular_{m+1} - R Euler_{m+1}/(m+1)] / q = sum_j c_mj u^(m-1-j) v^j.
Radial equation (X162 (1)) on constant data, degree d:  [omega R beta]_d = [p_psi (S - <S>)]_d  (D beta_d = 0).

Usage (repo root): SW_CORES=6-7 swarm/sw run M309 swarm/M309/review/ref_rows.py TOPM
Writes scratch/M309_ref/myrows_<TOPM>.json: rows c_mj (m = 2..TOPM) and radial residuals r_d (d = 1..TOPM+1).
"""
import json
import os
import sys
import time
from flint import fmpq, fmpq_mpoly_ctx

t0 = time.time()
TOPM = int(sys.argv[1]) if len(sys.argv) > 1 else 6
TOPD = TOPM + 1            # b, S through TOPM; radial through TOPM + 1
bn = {d: [f"b{d}_{i}" for i in range(d + 1)] for d in range(2, TOPD + 1)}
betan = {d: [f"be{d}_{i}" for i in range(d + 1)] for d in range(1, TOPD + 1)}
fn = [f"f{m}" for m in range(2, TOPM + 1)]
KP = max(4, (TOPD + 1)//2 + 1)        # profile coefficients through q^KP (4 for TOPM <= 7, as before)
prof = ([f"j{2*k}" for k in range(1, KP)] + [f"I{2*k}" for k in range(1, KP + 1)]
        + ["pp"] + [f"pp{2*k}" for k in range(1, KP + 1)])
names = ["u", "v"] + sum(bn.values(), []) + sum(betan.values(), []) + fn + prof
ctx = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ctx.gens()))
u, v = g["u"], g["v"]
zero, one = ctx.constant(0), ctx.constant(1)
q = u*u + v*v


def form(nms, d):
    return sum((g[nm]*u**(d - i)*v**i for i, nm in enumerate(nms)), zero)


def R(p):
    return u*p.derivative("v") - v*p.derivative("u")


def conv(a, b, d):
    return sum((x*b[d - i] for i, x in a.items() if (d - i) in b), zero)


def dfact(n):
    out = 1
    while n > 1:
        out *= n
        n -= 2
    return out


def mean(p, d):
    """theta-mean of a form of degree d (a polynomial in q)."""
    if d % 2:
        return zero
    out = zero
    for mon, c in p.to_dict().items():
        a, b = mon[0], mon[1]
        assert a + b == d
        if a % 2 == 0 and b % 2 == 0:
            rest = ctx.from_dict({(0, 0) + mon[2:]: c})
            out += rest*fmpq(dfact(a - 1)*dfact(b - 1), dfact(d))
    return out*q**(d//2)


# ---- sources
b = {0: one, 1: u}
for d in range(2, TOPD + 1):
    b[d] = form(bn[d], d)
b2 = {d: conv(b, b, d) for d in range(TOPD + 1)}
inv = {0: one}
for d in range(1, TOPD + 1):
    inv[d] = -sum((b2[j]*inv[d - j] for j in range(1, d + 1)), zero)
om = {2*k: g[f"j{2*k}"]*q**k for k in range(1, KP)}
Ipr = {2*k: g[f"I{2*k}"]*q**k for k in range(1, KP + 1)}
Ips = {2*k - 2: 2*k*g[f"I{2*k}"]*q**(k - 1) for k in range(1, KP + 1)}   # dI/dpsi = 2 dI/dq
pps = {0: g["pp"], **{2*k: g[f"pp{2*k}"]*q**k for k in range(1, KP + 1)}}
G = {0: one}
S = {}
for d in range(TOPD + 1):
    num = {i: G.get(i, zero) + conv(om, Ipr, i) for i in range(d + 1)}
    S[d] = conv(num, inv, d)
    if d % 2 == 0 and d + 2 <= TOPD:
        # q^(d/2) coefficient of G_psi + omega I_psi + p_psi <S> = 0;  G_psi at q^(d/2) = (d + 2) G_(d+2) / q
        Sm = {e: mean(S[e], e) for e in range(0, d + 1, 2)}
        rest = conv(om, Ips, d) + conv(pps, Sm, d)
        G[d + 2] = -rest*q*fmpq(1, d + 2)
beta = {0: zero}
for d in range(1, TOPD + 1):
    beta[d] = form(betan[d], d)
SI = {d: conv(S, Ipr, d) for d in range(TOPD + 2)}
SG = {d: conv(S, G, d) for d in range(TOPD + 1)}
Sb = {d: conv(S, beta, d) for d in range(TOPD)}
print(f"sources ({time.time() - t0:.1f} s); G2 = {G[2]}", flush=True)

# ---- radial residuals (constant data): r_d = [omega R beta]_d - [p_psi (S - <S>)]_d
Sc = {d: S[d] - mean(S[d], d) for d in S}
rad = {}
for d in range(1, TOPD + 1):
    rad[d] = conv(om, {e: R(beta[e]) for e in beta}, d) - conv(pps, Sc, d)

# ---- geometry
X = {1: (u, v, zero)}


def dot(A, B):
    return A[0]*B[0] + A[1]*B[1] + A[2]*B[2]


def det3(A, B, C):
    return (A[0]*(B[1]*C[2] - B[2]*C[1]) - A[1]*(B[0]*C[2] - B[2]*C[0]) + A[2]*(B[0]*C[1] - B[1]*C[0]))


def Wd(d):
    if d == 0:
        return (zero, zero, one)
    Xd = X.get(d, (zero, zero, zero))
    out = [Xd[2], zero, -Xd[0]]            # D X_d on constant data, unit circle, tau = 0
    for i, w in om.items():
        if d - i in X:
            for c in range(3):
                out[c] += w*R(X[d - i][c])
    return tuple(out)


def RX(i):
    return tuple(R(p) for p in X[i])


def euler(d):
    return sum((i*dot(X[i], Wd(d - i)) for i in X if i <= d), zero) - q*Sb.get(d - 2, zero)


def wrx(d):
    return sum((dot(RX(i), Wd(d - i)) for i in X if i <= d), zero)


def angular(d):
    return wrx(d) - SI[d]


def longit(d):
    ww = sum((dot(Wd(i), Wd(d - i)) for i in range(d + 1)), zero)
    return ww - sum((w*wrx(d - i) for i, w in om.items() if i <= d), zero) - SG[d]


def jac(d):
    out = zero
    for i in X:
        Xu = tuple(p.derivative("u") for p in X[i])
        for j in X:
            m = d + 2 - i - j
            if m < 0:
                continue
            Xv = tuple(p.derivative("v") for p in X[j])
            out += det3(Xu, Xv, Wd(m))
    return out - S[d]


rows = {}
h1, rem = divmod(angular(2) - R(euler(2))*fmpq(1, 2), q)
assert rem == 0
rows["c10"] = h1                       # degree-1 pairing
for m in range(2, TOPM + 1):
    T_ = -euler(m)*fmpq(1, m)
    X[m] = (zero, zero, T_)
    N_ = longit(m)*fmpq(1, 2)
    X[m] = (N_, zero, T_)
    L_ = -(jac(m - 1).integral("v")) + g[f"f{m}"]*u**m
    X[m] = (N_, L_, T_)
    assert euler(m) == 0 and longit(m) == 0 and jac(m - 1) == 0, m
    tot = angular(m + 1) - R(euler(m + 1))*fmpq(1, m + 1)
    h, rem = divmod(tot, q)
    assert rem == 0, m
    for j in range(m):
        c = zero
        for mon, co in h.to_dict().items():
            assert mon[0] + mon[1] == m - 1
            if mon[0] == m - 1 - j and mon[1] == j:
                c += ctx.from_dict({(0, 0) + mon[2:]: co})
        rows[f"c{m}{j}"] = c
    print(f"m={m}: rows built ({time.time() - t0:.1f} s)", flush=True)

os.makedirs("scratch/M309_ref", exist_ok=True)
out = {"names": names, **{k_: str(v_) for k_, v_ in rows.items()},
       **{f"r{d}": str(p) for d, p in rad.items()},
       **{f"X{m}_{c}": str(X[m][c]) for m in X for c in range(3)}}
json.dump(out, open(f"scratch/M309_ref/myrows_{TOPM}.json", "w"), indent=0)
print(f"written scratch/M309_ref/myrows_{TOPM}.json ({time.time() - t0:.1f} s)")
