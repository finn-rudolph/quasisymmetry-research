"""M17 independent check of Theorem C's ranks (M12, X2) in Cartesian coordinates. No code shared with M12/X2/P1.

Formulation: flat metric delta, background field B (Taylor series at the base point). A metric variation h is
allowed (general form) iff h(B,B) = 0, tr h = 0, L_B sigma = 0 with sigma = h B; Boozer form adds sigma x grad psi = 0.
Rows: linearised Ricci (constant coefficients on the flat background) dRic(h_r) = 0 for every homogeneous part
r <= N (all six components through degree N-2), and Raychaudhuri dRic(h)(B,B) at degree N-1, evaluated with an
auxiliary allowed extension h_{N+1} (the Raychaudhuri row is first order on allowed variations, so its value does
not depend on that extension; the extension's free part is subtracted).
top-k kernel = kernel restricted to variations with zero (N-k)-jet (P1/M12's M_N^{>N-k}).

usage: cart_kernel.py N form(general|boozer) bg(seedA|seedC|seedD|random[:seed]) kmax [prime]
"""
import sys, itertools, time
import numpy as np
import flint

N = int(sys.argv[1]); FORM = sys.argv[2]; BG = sys.argv[3]; KMAX = int(sys.argv[4])
P = int(sys.argv[5]) if len(sys.argv) > 5 else 50331653
assert flint.fmpz(P).is_prime()


def inv(a):
    return pow(int(a) % P, P - 2, P)


def q(s):  # rational string -> mod p
    if '/' in s:
        a, b = s.split('/'); return int(a) * inv(int(b)) % P
    return int(s) % P


# ---------------- dense truncated series in 3 variables mod P ----------------
class T:
    def __init__(self, a, n):
        self.a = a % P; self.n = n

    @staticmethod
    def mask(n):
        i = np.arange(n + 1)
        return (i[:, None, None] + i[None, :, None] + i[None, None, :]) <= n

    @staticmethod
    def low(n, d):  # mask of degree <= d in an array of size n+1
        i = np.arange(n + 1)
        return (i[:, None, None] + i[None, :, None] + i[None, None, :]) <= d

    @staticmethod
    def zero(n):
        return T(np.zeros((n + 1,) * 3, dtype=np.int64), n)

    @staticmethod
    def const(c, n):
        z = T.zero(n); z.a[0, 0, 0] = c % P; return z

    @staticmethod
    def var(k, n, c0=0):
        z = T.const(c0, n); idx = [0, 0, 0]; idx[k] = 1; z.a[tuple(idx)] = 1; return z

    def __add__(s, o):
        o = o if isinstance(o, T) else T.const(o, s.n); return T(s.a + o.a, s.n)
    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, T) else T.const(o, s.n); return T(s.a - o.a, s.n)

    def __neg__(s):
        return T(-s.a, s.n)

    def __mul__(s, o):
        if not isinstance(o, T):
            return T(s.a * (o % P), s.n)
        n = s.n; c = np.zeros_like(s.a)
        for (i, j, k) in np.argwhere(s.a):
            if i + j + k > n:
                continue
            c[i:, j:, k:] = (c[i:, j:, k:] + int(s.a[i, j, k]) * o.a[:n + 1 - i, :n + 1 - j, :n + 1 - k]) % P
        c[~T.mask(n)] = 0
        return T(c, n)
    __rmul__ = __mul__

    def d(s, k):
        n = s.n; b = np.zeros_like(s.a)
        idx = np.arange(1, n + 1); shp = [1, 1, 1]; shp[k] = n
        src = [slice(None)] * 3; src[k] = slice(1, None)
        dst = [slice(None)] * 3; dst[k] = slice(0, n)
        b[tuple(dst)] = s.a[tuple(src)] * idx.reshape(shp) % P
        return T(b, n)

    def inv(s):  # 1/s, s(0) != 0
        c0 = int(s.a[0, 0, 0]); ic = inv(c0)
        u = s * ic - 1  # s = c0 (1 + u)
        out = T.const(1, s.n); pw = T.const(1, s.n)
        for _ in range(s.n):
            pw = pw * (-u); out = out + pw
        return out * ic

    def sqrt_series(s, r0):  # sqrt with value r0 at 0 (r0^2 = s(0))
        assert (r0 * r0 - int(s.a[0, 0, 0])) % P == 0
        u = s * inv(r0 * r0) - 1
        out = T.const(1, s.n); pw = T.const(1, s.n); cf = 1
        for kk in range(1, s.n + 1):
            cf = cf * ((1 - 2 * (kk - 1)) % P) % P * inv(2 * kk) % P  # binom(1/2, kk)
            pw = pw * u; out = out + pw * cf
        return out * r0


# ---------------- background ----------------
SEEDS = {  # P1's Solov'ev seeds: c1, c2, c3, c4, f0, R0, Z0 (swarm/P1/rigid_rank.py); psi = Psi - Psi0
    'A': ('13/10', '7/10', '-9/20', '11/100', '19/10', '21/20', '3/10'),
    'C': ('-3/5', '11/10', '4/5', '-7/50', '7/5', '6/5', '-2/5'),
    'D': ('1', '1/3', '-2/7', '3/40', '5/3', '9/10', '1/2'),
}


def background(n):
    """returns B (3 series) and psi (series) at the base point, truncated at degree n."""
    if BG.startswith('seed'):
        c1, c2, c3, c4, f0, R0, Z0 = (q(v) for v in SEEDS[BG[4:]])
        x = T.var(0, n, R0); y = T.var(1, n); zz = T.var(2, n, Z0)
        sig = x * x + y * y
        Psi = sig * sig * (c1 * inv(8)) + zz * zz * (c2 * inv(2)) + sig * c3 + (sig * sig - sig * zz * zz * 4) * c4
        Psig = sig * (c1 * inv(4)) + c3 + (sig * 2 - zz * zz * 4) * c4
        PZ = zz * c2 - sig * zz * 8 * c4
        Psi0 = int(Psi.a[0, 0, 0])
        F = (T.const(f0 * f0, n) - (Psi - Psi0) * (2 * c2)).sqrt_series(f0)
        isig = sig.inv()
        B = [-(PZ * x + F * y) * isig, (F * x - PZ * y) * isig, Psig * 2]
        psi = Psi - Psi0
        # checks: grad Psi = (2 x Psig, 2 y Psig, PZ); B.grad psi = 0; div B = 0
        gp = [psi.d(0), psi.d(1), psi.d(2)]
        assert np.all((gp[0] - x * Psig * 2).a[T.low(n, n - 1)] == 0)
        bp = B[0] * gp[0] + B[1] * gp[1] + B[2] * gp[2]
        assert np.all(bp.a[T.low(n, n - 1)] == 0), 'B.grad psi != 0'
        dv = B[0].d(0) + B[1].d(1) + B[2].d(2)
        assert np.all(dv.a[T.low(n, n - 1)] == 0), 'div B != 0'
        return B, psi
    seed = int(BG.split(':')[1]) if ':' in BG else 1
    rng = np.random.default_rng(seed)

    def rnd(deg, lin):
        z = T.zero(n)
        for (i, j, k) in itertools.product(range(deg + 1), repeat=3):
            if 1 <= i + j + k <= deg:
                z.a[i, j, k] = rng.integers(0, P)
        for kk, c in enumerate(lin):
            idx = [0, 0, 0]; idx[kk] = 1; z.a[tuple(idx)] = c
        return z
    # Clebsch field B = grad psi x grad phi: div-free, B.grad psi = 0 exactly; B(0) = (1,0,0)x(0,1,0)=e_z
    psi = rnd(n, (1, 0, 0)); phi = rnd(n, (0, 1, 0))
    gp = [psi.d(k) for k in range(3)]; gf = [phi.d(k) for k in range(3)]
    B = [gp[1] * gf[2] - gp[2] * gf[1], gp[2] * gf[0] - gp[0] * gf[2], gp[0] * gf[1] - gp[1] * gf[0]]
    return B, psi


# ---------------- linear system ----------------
def monos(d):
    return [(i, j, d - i - j) for i in range(d + 1) for j in range(d - i + 1)]


PAIRS = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


def build(m0, nB, B, psi, boozer):
    """columns: h_r (r = m0..N+1); returns rank data."""
    BB = {(a, b): B[a] * B[b] for a in range(3) for b in range(3)}
    dB = [[B[l].d(k) for k in range(3)] for l in range(3)]  # dB[l][k] = d_k B_l
    acc = [sum((B[l] * dB[m][l] for l in range(3)), T.zero(nB)) for m in range(3)]  # a_m = B.grad B_m
    Tm = {(m, l, k): B[m] * dB[l][k] for m in range(3) for l in range(3) for k in range(3)}  # B_m d_k B_l
    gpsi = [psi.d(k) for k in range(3)]
    rows = {}

    def rid(key):
        if key not in rows:
            rows[key] = len(rows)
        return rows[key]

    cols = []  # (r, pair, mono)
    for r in range(m0, N + 2):
        for pr in PAIRS:
            for mu in monos(r):
                cols.append((r, pr, mu))
    entries = []  # (row, col, val)

    def add_series(colidx, tag, ser, mu, dlo, dhi, coef=1):
        """add coef * X^mu * ser restricted to output degrees dlo..dhi"""
        if coef % P == 0:
            return
        r = sum(mu)
        for d in range(max(dlo, r), dhi + 1):
            e = d - r
            if e > nB:
                raise ValueError('background truncated too low')
            for nu in monos(e):
                v = int(ser.a[nu])
                if v:
                    out = (nu[0] + mu[0], nu[1] + mu[1], nu[2] + mu[2])
                    entries.append((rid(tag + (out,)), colidx, v * coef % P))

    for ci, (r, (a, b), mu) in enumerate(cols):
        sym = 1 if a == b else 2
        # h(B,B) through degree N+1
        add_series(ci, ('hBB',), BB[(a, b)], mu, m0, N + 1, sym)
        # trace
        if a == b:
            entries.append((rid(('tr', mu)), ci, 1))
        # L_B sigma_k = BB_lm d_l h_km + a_m h_km + (B_m d_k B_l) h_lm, through degree N
        hk = [(a, b)] if a == b else [(a, b), (b, a)]  # (k, m) with h_km = X^mu
        for (k, mm) in hk:
            for l in range(3):
                if mu[l]:
                    nu = list(mu); nu[l] -= 1
                    add_series(ci, ('LBs', k), BB[(l, mm)], tuple(nu), m0 - 1, N, mu[l])
            add_series(ci, ('LBs', k), acc[mm], mu, m0 - 1, N)
        for k in range(3):
            for (l, mm) in hk:
                add_series(ci, ('LBs', k), Tm[(mm, l, k)], mu, m0 - 1, N)
        # Boozer: sigma x grad psi = 0 through degree N; sigma_k = h_km B_m
        if boozer:
            for (k, mm) in hk:  # sigma_k += X^mu B_mm
                for kk in range(3):
                    # (sigma x g)_kk = sigma_{kk+1} g_{kk+2} - sigma_{kk+2} g_{kk+1}
                    i1, i2 = (kk + 1) % 3, (kk + 2) % 3
                    if k == i1:
                        add_series(ci, ('bz', kk), B[mm] * gpsi[i2], mu, m0, N)
                    if k == i2:
                        add_series(ci, ('bz', kk), B[mm] * gpsi[i1], mu, m0, N, -1)
        # linearised Ricci (flat, constant coefficients): R_kl = 1/2 (d_c d_k h_lc + d_c d_l h_kc - Lap h_kl - d_k d_l tr h)
        hfull = {}
        for (k, mm) in hk:
            hfull[(k, mm)] = 1
        ric = {}

        def addm(kl, coefv, der):
            # coefv * d^der X^mu
            nu = list(mu); c = coefv
            for ax in der:
                if nu[ax] == 0:
                    return
                c = c * nu[ax]; nu[ax] -= 1
            ric.setdefault(kl, {}); key = tuple(nu)
            ric[kl][key] = (ric[kl].get(key, 0) + c) % P
        i2 = inv(2)
        for k in range(3):
            for l in range(k, 3):
                for c in range(3):
                    if (l, c) in hfull: addm((k, l), i2, (c, k))
                    if (k, c) in hfull: addm((k, l), i2, (c, l))
                if (k, l) in hfull:
                    for c in range(3): addm((k, l), -i2 % P, (c, c))
                if a == b:
                    addm((k, l), -i2 % P, (k, l))
        if r <= N:
            for kl, poly in ric.items():
                for nu, v in poly.items():
                    if v:
                        entries.append((rid(('ric', kl, nu)), ci, v))
        # Raychaudhuri at degree N-1: sum_kl R_kl B_k B_l (R symmetric, stored for k<=l)
        for kl, poly in ric.items():
            k, l = kl; w = 1 if k == l else 2
            for nu, v in poly.items():
                if v:
                    add_series(ci, ('ray',), BB[(k, l)], nu, N - 1, N - 1, v * w)
    return cols, rows, entries


def rank_of(nr, nc, entries, colsel=None):
    if colsel is not None:
        remap = {c: i for i, c in enumerate(colsel)}
        ent = [(r, remap[c], v) for (r, c, v) in entries if c in remap]
        nc = len(colsel)
    else:
        ent = entries
    Mx = [[0] * nc for _ in range(nr)]
    for (r, c, v) in ent:
        Mx[r][c] = (Mx[r][c] + v) % P
    return flint.nmod_mat(Mx, P).rank() if nr and nc else 0


t0 = time.time()
boozer = FORM == 'boozer'
B, psi = background(N + 2)
out = []
for k in range(1, KMAX + 1):
    m0 = N - k + 1
    cols, rows, entries = build(m0, N + 2, B, psi, boozer)
    nc = len(cols)
    rk = rank_of(len(rows), nc, entries)
    top = [i for i, c in enumerate(cols) if c[0] == N + 1]
    # free part at degree N+1: same system restricted to h_{N+1} columns (rows unchanged)
    rk_top = rank_of(len(rows), nc, entries, top)
    null_total = nc - rk; null_ext = len(top) - rk_top
    out.append(null_total - null_ext)
    print(f'N={N} form={FORM} bg={BG} p={P} top-{k} (cols deg>={m0}): nullity {null_total - null_ext} '
          f'[total {null_total}, ext-free {null_ext} (expect {2*(N+3)*(N+2)//2 + 2*(N+2) if not boozer else "-"})] '
          f'{time.time()-t0:.1f}s', flush=True)
print('top-k nullities:', out, flush=True)
