"""Gauge generators of P_N at an axisymmetric base (full parametrisation) and decomposition of the odd tangent
directions of A_N and B_n at a symmetric seed into gauge / remainder (support by order).
Gauges (x = sum r^n x_n, psi = r^2/2, rotating frame):
  z-translation: dx_0 = e_z;  rotation / phi -> phi + f(psi), f = c psi^k: dx = -f z^ x,  dbeta = -G f'
  theta -> theta + g(psi), g = c psi^k: dx = -g d_th x, dB = -g d_th B, dbeta = -g d_th beta - I g'.
usage: gauge.py sym_seed.pkl [free_pp]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from m10tools import Bif, parity_flat
raw = pickle.load(open(sys.argv[1], 'rb')); N, n = raw['N'], raw['n']
free_pp = len(sys.argv) > 2 and sys.argv[2] == '1'
bs = Bif(raw['z0'], N, n, sym=True, free_pp=free_pp)
bf = Bif(raw['z0'], N, n, sym=False, free_pp=free_pp)
pz = {k: ([np.array(a) for a in v] if isinstance(v, list) else np.array(v)) for k, v in bs.pa.unpack(jnp.array(bs.za0)).items()}
za = np.array(bf.pa.pack(pz)); vf = bs.V1(raw['v_sym'])[bf.g1]
mk = np.array(ravel_pytree(bf.pa.mask())[0]) > 0.5
par = parity_flat(bf.pa)[mk]


def dth(a, n):
    ms = list(range(n % 2, n + 1, 2)); nc = len(ms); out = np.zeros_like(a)
    for i, m in enumerate(ms):
        if m == 0: continue
        j = nc + [mm for mm in ms if mm > 0].index(m)
        out[j] += -m * a[i]; out[i] += m * a[j]
    return out


def zero():
    return {k: ([np.zeros_like(a) for a in v] if isinstance(v, list) else np.zeros_like(v)) for k, v in pz.items()}


def flux(arr, first, n):     # coefficient of r^n of a flux function stored as r^first, r^(first+2), ...
    j = (n - first) // 2
    return arr[j] if (n - first) % 2 == 0 and 0 <= j < len(arr) else 0.0


def gen(kind, k):
    d = zero(); X, Be, Bb = pz['x'], pz['beta'], pz['B']
    G, I = pz['G'], pz['I']
    if kind == 'z':
        d['x'][0][0, 0, 2] = 1.0; return d
    c = 1.0 / 2 ** k                          # psi^k = r^(2k) / 2^k
    for nn in range(N + 1):
        if nn - 2 * k < 0: continue
        src = X[nn - 2 * k]
        if src.shape[0] != d['x'][nn].shape[0]:
            tmp = np.zeros_like(d['x'][nn]); ms_s = list(range((nn - 2 * k) % 2, nn - 2 * k + 1, 2)); ms_t = list(range(nn % 2, nn + 1, 2))
            # embed source harmonics into target layout (same parity, higher degree)
            nc_s, nc_t = len(ms_s), len(ms_t)
            for i, m in enumerate(ms_s): tmp[ms_t.index(m)] = src[i]
            for i, m in enumerate([mm for mm in ms_s if mm > 0]): tmp[nc_t + [mm for mm in ms_t if mm > 0].index(m)] = src[nc_s + i]
            src = tmp
        if kind == 'phi':
            d['x'][nn] += -c * np.stack([-src[..., 1], src[..., 0], 0 * src[..., 2]], -1)
        else:
            d['x'][nn] += -c * dth(src, nn)
    if kind == 'th':
        for nn in range(1, N + 1):
            if nn - 2 * k < 1: continue
            s = Bb[nn - 2 * k - 1]; ms_s = list(range((nn - 2 * k) % 2, nn - 2 * k + 1, 2)); ms_t = list(range(nn % 2, nn + 1, 2))
            tmp = np.zeros_like(d['B'][nn - 1]); nc_s, nc_t = len(ms_s), len(ms_t)
            for i, m in enumerate(ms_s): tmp[ms_t.index(m)] = s[i]
            for i, m in enumerate([mm for mm in ms_s if mm > 0]): tmp[nc_t + [mm for mm in ms_t if mm > 0].index(m)] = s[nc_s + i]
            d['B'][nn - 1] += -c * dth(tmp, nn)
    for nn in range(N):
        if kind == 'th' and nn - 2 * k >= 0:
            s = Be[nn - 2 * k]; ms_s = list(range((nn - 2 * k) % 2, nn - 2 * k + 1, 2)); ms_t = list(range(nn % 2, nn + 1, 2))
            tmp = np.zeros_like(d['beta'][nn]); nc_s, nc_t = len(ms_s), len(ms_t)
            for i, m in enumerate(ms_s): tmp[ms_t.index(m)] = s[i]
            for i, m in enumerate([mm for mm in ms_s if mm > 0]): tmp[nc_t + [mm for mm in ms_t if mm > 0].index(m)] = s[nc_s + i]
            d['beta'][nn] += -c * dth(tmp, nn)
        if k >= 1 and nn % 2 == 0:            # - F(psi) * k c psi^(k-1), F = G (phi) or I (theta); m = 0 entry
            F = G if kind == 'phi' else I; first = 0 if kind == 'phi' else 2
            # k psi^(k-1) = k r^(2k-2) / 2^(k-1);  F(psi) = sum_j F_j r^j
            acc = 0.0
            for j in range(0, nn + 1):
                if nn - j == 2 * k - 2: acc += flux(F, first, j) * k / 2 ** (k - 1)
            d['beta'][nn][0] += -acc
    return d


gens = {('z', 0): gen('z', 0)}
for k in range(0, 4): gens[('phi', k)] = gen('phi', k)
for k in range(0, 3): gens[('th', k)] = gen('th', k)
Ja = np.array(bf.Ja(za))
Gm = []
for key, d in gens.items():
    flat = np.array(ravel_pytree(d)[0])[mk]
    print("gauge %-8s |dz| %.2e  |Ja dz| %.1e  odd part %.2e" % (key, np.linalg.norm(flat), np.linalg.norm(Ja @ flat), np.linalg.norm(flat[par > 0])))
    Gm.append(flat)
Gm = np.array(Gm).T
s, Vt = np.linalg.svd(Ja, full_matrices=False)[1:]; rk = int(np.sum(s > 1e-10 * s[0])); KA = Vt[rk:].T
KAo = KA @ np.linalg.svd(KA[par > 0], full_matrices=True)[2][np.linalg.matrix_rank(KA[par > 0], 1e-9):].T
print("T A_N: %d, odd %d; rank of gauges %d; rank [odd T A, gauges] %d" % (KA.shape[1], KAo.shape[1], np.linalg.matrix_rank(Gm, 1e-9),
      np.linalg.matrix_rank(np.concatenate([KAo, Gm], 1), 1e-8)))
# labels of free entries by (key, order)
lab = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), bf.pa.zeros()); names = []
for key in ('x', 'beta', 'B'):
    for i, a in enumerate(lab[key]):
        names.append('%s%d' % (key, i + (1 if key == 'B' else 0))); a[...] = len(names)
for key in ('G', 'I', 'iota', 'pp'):
    for j in range(len(lab[key])):
        names.append('%s[%d]' % (key, j)); lab[key][j] = len(names)
L = (np.array(ravel_pytree(lab)[0])[mk] - 1).astype(int)


def complement(Kx, lab_):
    Q = np.linalg.qr(Gm)[0]
    R = Kx - Q @ (Q.T @ Kx)
    U, s, _ = np.linalg.svd(R, full_matrices=False); r = int(np.sum(s > 1e-8 * max(s[0], 1e-300))); U = U[:, :r]
    print("%s modulo gauges: %d directions; support (norm per block, summed over the basis):" % (lab_, r))
    w = np.zeros(len(names))
    for i in range(len(L)): w[L[i]] += np.sum(U[i] ** 2)
    print("   " + "  ".join("%s %.2f" % (names[i], w[i]) for i in range(len(names)) if w[i] > 1e-6))
    return U


complement(KAo, "odd T A_N")
s, Vt = np.linalg.svd(bf.cons_jac(za, vf), full_matrices=False)[1:]; rk = int(np.sum(s > 1e-10 * s[0])); KB = Vt[rk:].T[:bf.na]
KB = np.linalg.svd(KB, full_matrices=False)[0][:, :np.linalg.matrix_rank(KB, 1e-9)]
KBo = KB @ np.linalg.svd(KB[par > 0], full_matrices=True)[2][np.linalg.matrix_rank(KB[par > 0], 1e-9):].T
print("T B_n projected to z0: %d, odd %d" % (KB.shape[1], KBo.shape[1]))
complement(KBo, "odd T B_n (z0 part)")
