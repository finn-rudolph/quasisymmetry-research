"""M7 validation of tpsa_tower.py by an independent Cartesian recomputation.

Random inputs (data sig,kap,tau, free functions, constants), Taylor degree K. The frame components of X_1..X_N
from the scheme are mapped to Cartesian Taylor series (Frenet frame integrated as a power series by its own
recursion), and E, g_thz, Jac, g_rth are recomputed in Cartesian components with plain d/ds (no Frenet formulas).
Checks on all valid Taylor coefficients:
 (a) non-mean harmonics of E^(n) = 0, (b) d/ds g_thz^(n) non-mean = 0, (c) Jac^(n) = j_n delta_k0,
 (d') d/ds dz g_rth^(n-1) = d/ds dz-part of Phi_n (TPSA), (e) Q^(m) = 0 (m odd), top-harmonic identities.
usage: check_cart.py N K [planar]
"""
import sys
import numpy as np
import jax.numpy as jnp
from tpsa_tower import Tower, zharm, TP

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
K = int(sys.argv[2]) if len(sys.argv) > 2 else 14
planar = len(sys.argv) > 3 and 'planar' in sys.argv[3]
infl = len(sys.argv) > 3 and 'infl' in sys.argv[3]
if infl:
    from tpsa_infl import InflTower
    tw = InflTower(N, K, planar=planar)
else:
    tw = Tower(N, K, planar=planar)
rng = np.random.default_rng(1)
xf = np.zeros(tw.nfull)
for nm, sl in tw.sl.items():
    L = sl.stop - sl.start
    xf[sl] = rng.normal(size=L) * (0.5 ** np.arange(L) * 0.7 if L == tw.K1 else 0.5)
xf[tw.sl['sig'].start + 1] = 0.8
xf[tw.sl['kap'].start] = 1.1
xf[tw.sl['j1'].start] = 0.9
if planar:
    xf[~tw.free] = 0.0
xf[tw.sl['sig'].start] = 1.0
if infl:
    xf[tw.sl['sig'].start + 1] = 0.0
    xf[tw.sl['sig'].start + 2] = 0.7
r, groups, B = tw.residual(jnp.array(xf[tw.ifree]), jnp.array(xf), parts=True)
print('N', N, 'K', K, 'planar', planar, 'groups', groups)
for k, v in B['info'].items():
    print('identity', k, 'max', float(jnp.max(jnp.abs(v.c[:, :v.v + 1]))))
X, Xt, Xz = B['X'], B['Xt'], B['Xz']
for n in range(2, N + 2):
    P = tw.proj(tw.phi(n, X, Xt, Xz), [(n, 'c'), (n, 's')])
    print(f'top harmonic of Phi_{n}: max {float(jnp.max(jnp.abs(P.c[:, :P.v + 1]))):.1e}, valid deg {P.v}')
    if planar:
        Pc = tw.proj(tw.phi(n, X, Xt, Xz), [h for h in zharm(n) if h[1] == 'c'])
        print(f'   planar: cos harmonics of Phi_{n}: max {float(jnp.max(jnp.abs(Pc.c[:, :Pc.v + 1]))):.1e}')

K1 = tw.K1
conv = lambda a, b: np.array(TP.conv(jnp.array(a), jnp.array(b)))
sig, kap, tau = [np.array(B[k].c) for k in ('sig', 'kap', 'tau')]
sk, st = conv(sig, kap), conv(sig, tau)
t = np.zeros((3, K1)); nn = np.zeros((3, K1)); bb = np.zeros((3, K1))
t[0, 0] = nn[1, 0] = bb[2, 0] = 1.0
for j in range(K):
    for c in range(3):
        t[c, j + 1] = np.sum(sk[:j + 1] * nn[c, j::-1]) / (j + 1)
        nn[c, j + 1] = (np.sum(-sk[:j + 1] * t[c, j::-1]) + np.sum(st[:j + 1] * bb[c, j::-1])) / (j + 1)
        bb[c, j + 1] = -np.sum(st[:j + 1] * nn[c, j::-1]) / (j + 1)
print('frame orthonormality defect', np.max(np.abs(conv(t, t).sum(0)[:K1] - np.eye(1, K1)[0])),
      np.max(np.abs(conv(t, nn).sum(0))), np.max(np.abs(conv(nn, bb).sum(0))))
r0 = np.zeros((3, K1))
for c in range(3):
    r0[c, 1:] = conv(sig, t[c])[:K] / np.arange(1, K1)
Nz, zg = tw.Nz, tw.z
dsd = lambda a: np.concatenate([a[..., 1:] * np.arange(1, a.shape[-1]), np.zeros(a.shape[:-1] + (1,))], -1)
Dz = np.array(tw.Dz)
# Cartesian fields (3, Nz, K1) and validity
Xc, V = [None], [K]
for n in range(1, N + 1):
    comps = [np.array(X[n][i].c) for i in range(3)]
    V.append(min(X[n][i].v for i in range(3)))
    Xc.append(sum(conv(comps[i][None], fr[:, None, :]) for i, fr in ((0, t), (1, nn), (2, bb))))
Xs = [np.broadcast_to(dsd(r0)[:, None, :], (3, Nz, K1))] + [dsd(Xc[n]) for n in range(1, N + 1)]
Xzz = [np.zeros((3, Nz, K1))] + [np.einsum('zy,cyk->czk', Dz, Xc[n]) for n in range(1, N + 1)]
Vs = [K - 1] + [V[n] - 1 for n in range(1, N + 1)]
d3 = lambda a, b: conv(a, b).sum(0)
crs = lambda a, b: np.array([conv(a[1], b[2]) - conv(a[2], b[1]), conv(a[2], b[0]) - conv(a[0], b[2]),
                             conv(a[0], b[1]) - conv(a[1], b[0])])
mean = lambda F: F.mean(0)
nonmean = lambda F: F - F.mean(0, keepdims=True)
out = {}
for n in range(1, N + 1):
    E = sum(d3(Xs[a], Xs[n - a]) for a in range(n + 1)); vE = min(Vs[a] for a in range(n + 1))
    En = nonmean(E)
    if infl and n >= 2:
        hs_ = zharm(n, kmin=1)
        M0 = np.array(dict(tw.pts)[f'a{n}'])
        wv = np.array(tw.w.c); pref = conv(np.array((B['kap'] * 0.0).c) + np.array(conv(np.array(B['tau'].c) * 0 + 0, wv)), wv) * 0
        nus = np.array(xf[tw.sl['kap']]); sigs = np.array(B['sig'].c)
        rat = np.array(TP.conv(jnp.array(nus), jnp.array(np.array((B['sig'].inv()).c))))
        pref = -2.0 * conv(rat, wv)
        pred = sum(np.outer(tw.basis(h), pref * M0[i]) for i, h in enumerate(hs_))
        En = En - pred
        vE = min(vE, tw.w.v)
    out[f'a{n}'] = np.max(np.abs(En[:, :vE + 1]))
    G = sum(d3(Xs[a], Xzz[n - a]) for a in range(n + 1)); vG = vE - 1
    out[f'b{n}'] = np.max(np.abs(nonmean(dsd(G))[:, :vG + 1]))
    J = sum((a + 1) * d3(Xc[a + 1], crs(Xs[b], Xzz[n - a - b])) for a in range(n) for b in range(n - a)
            if n - a - b >= 1)
    vJ = min(V[1:n + 1]) - 1
    jn = xf[tw.sl['j1'].start] if n == 1 else (xf[tw.sl[f'j{n}'].start] if n % 2 == 1 else 0.0)
    Jm = J.copy(); Jm[:, 0] -= jn
    out[f'c{n}'] = np.max(np.abs(Jm[:, :vJ + 1]))
# (d'): g_rth^(m) = sum_{a=1}^{m+1} a X_a . Xs_{m+1-a}; compare ds dz g_rth^(n-1) with ds of Phi_n non-mean
Grt = {}
for m in range(0, N):
    Grt[m] = sum(a * d3(Xc[a], Xs[m + 1 - a]) for a in range(1, m + 2))
for n in range(2, N + 1):
    lhs = dsd(np.einsum('zy,yk->zk', Dz, Grt[n - 1]))
    P = tw.phi(n, X, Xt, Xz)
    rhs = dsd(nonmean(np.array(P.c)))
    v = min(P.v, min(V[1:n + 1]) - 2) - 1
    out[f'd{n - 1}'] = np.max(np.abs(lhs - rhs)[:, :v + 1]) / (1 + np.max(np.abs(rhs[:, :v + 1])))
# (e)
lam, Pc = B['lam'], B['P']
for m in range(1, N, 2):
    Em = {j: mean(sum(d3(Xs[a], Xs[j - a]) for a in range(j + 1))) for j in range(0, m + 2)}
    Gm = {j: mean(Grt[j]) for j in range(0, m + 1)}
    lm = lambda i: float(lam[i]) if i in lam else 0.0
    LE = lambda j: sum(lm(i) * Em[j - i] for i in range(0, j + 1))
    LG = lambda j: sum(lm(i) * Gm[j - i] for i in range(0, j + 1))
    Q = sum(-lm(i) * (m + 1 - i) * LE(m + 1 - i) + lm(i) * dsd(LG(m - i)) for i in range(0, m + 1))
    Q[0] -= float(Pc[m])
    v = min(V[1:m + 2]) - 2
    if infl:
        nus = np.array(xf[tw.sl['kap']]); wv = np.array(tw.w.c)
        rat = np.array(TP.conv(jnp.array(nus), jnp.array(np.array((B['sig'].inv()).c))))
        Q = Q - 2.0 * (m + 1) * conv(rat, wv) * float(np.array(dict(tw.pts)[f'e{m}']))
        v = min(v, tw.w.v)
    out[f'e{m}'] = np.max(np.abs(Q[:v + 1]))
for k in sorted(out):
    print(f'{k}: {out[k]:.2e}')
