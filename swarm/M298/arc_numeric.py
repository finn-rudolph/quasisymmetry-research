"""M298: numerical test of Lemma 1 of arc.md (the arc estimate) on model meridians.

The exact rows and transports of rows_r.py hold over a free differential algebra, so any smooth
periodic specialisation of the free coefficient functions (with every T-symbol set to the
derivative of its function, and T rho = t rho, T b = g b, T A = 0 imposed) is a valid instance of
the linear meridian system.  On such an instance, for a mode n, this script

  1. builds the scaled 8x8 generator Mhat(l) (T Z~ = Mhat Z~ for the phase-removed scaled states
     (y,d,u,e,s,w,h,R)) and the scaled rows C_0..C_5 by the recursion
     C_{i+1} = lam^{d_i-d_{i+1}} (T C_i + C_i Mhat), with T = d/dl by FFT;
  2. slaves U = (y,d,u,e,s,h) to (W,R) by the six rows at each grid point;
  3. forms the slow 2x2 system B(l) and the observation row sigma(l) (the h slot);
  4. integrates Psi' = B Psi on an arc Gamma and computes the observability constant
     c_obs = s_min([phi_1, phi_2, -1]) / sqrt(#points),  phi = sigma Psi  (L2 proxy of Lemma O);
     for isodynamic data sigma is divided by xi (Lemma 1, the H-ideal scaling).

Expected (Lemma 1): c_obs bounded below uniformly in N >= N_0, in xi (after the xi^j scaling) and
smooth in N, with no resonance at n A oint I' in 2 pi Z (n A never enters the scaled coefficients).

Float64 throughout: this is numerical evidence, not exact.
Run: SW_TIMEOUT=1800 swarm/sw run M298 swarm/M298/arc_numeric.py
"""
import os
import sys
import time
import zlib

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rows_r as R  # noqa: E402  (re-derives the rows; runs C1-C6)

T0 = time.time()
Zs = [R.y, R.d, R.u, R.e, R.s, R.h, R.w, R.rh]   # U first, then W, R
D = R.D
PZ = [R.Py, R.e, R.Pu, R.Pe, R.Ps, sp.Integer(0), R.Pw, R.Prh]
C0 = sp.expand(R.row)
weights = [0, 1, 1, 2, 3, 1, 5, 3]
dexp = [5, 5, 6, 7, 8, 9]


def dpoly(ex):
    """Coefficients (low to high) of a polynomial in D."""
    ex = sp.expand(ex)
    if ex == 0:
        return [sp.Integer(0)]
    p = sp.Poly(ex, D)
    cs = p.all_coeffs()[::-1]
    return cs


Mcoef = [[dpoly(sp.expand(PZ[i]).coeff(Zs[j])) for j in range(8)] for i in range(8)]
Ccoef = [dpoly(C0.coeff(Zs[j])) for j in range(8)]
for i in range(8):   # linearity
    rest = sp.expand(PZ[i]-sum(sp.expand(PZ[i]).coeff(z)*z for z in Zs))
    assert rest == 0, ("nonlinear transport", i, rest)
assert sp.expand(C0-sum(C0.coeff(z)*z for z in Zs)) == 0
allexpr = [c for row in Mcoef for e in row for c in e]+[c for e in Ccoef for c in e]
extra = {"m": R.m, "H": R.H, "J": R.J, "Ip": R.Ip, "pu": R.pu}
syms = sorted(set().union(*[sp.sympify(c).free_symbols for c in allexpr]
                          + [v.free_symbols for v in extra.values()]), key=lambda z: z.name)
print(f"symbolic part done: {len(syms)} free symbols ({time.time()-T0:.0f}s)")
lam_M = [[[sp.lambdify(syms, c, "numpy") for c in e] for e in row] for row in Mcoef]
lam_C = [[sp.lambdify(syms, c, "numpy") for c in e] for e in Ccoef]
lam_x = {k: sp.lambdify(syms, v, "numpy") for k, v in extra.items()}

NL = 512
L = 2*np.pi
lgrid = np.arange(NL)*L/NL
kfreq = np.fft.fftfreq(NL, d=L/NL)*2*np.pi


def ddl(f):
    f = np.asarray(f)
    if f.ndim == 0 or np.allclose(f, f.flat[0]):
        return np.zeros(NL)
    return np.real_if_close(np.fft.ifft(1j*kfreq*np.fft.fft(f)), tol=1e6)


def ddl_c(f):
    return np.fft.ifft(1j*kfreq[:, None]*np.fft.fft(f, axis=0), axis=0)


def arbitrary(name):
    rng = np.random.default_rng(zlib.crc32(name.encode()))
    c0, c1, c2 = rng.uniform(-0.5, 0.5), rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3)
    p1, p2 = rng.uniform(0, 2*np.pi, 2)
    return c0+c1*np.cos(lgrid+p1)+c2*np.sin(2*lgrid+p2)


def make_data(case, xi=None):
    rho = 2+0.6*np.cos(lgrid)+0.2*np.sin(2*lgrid)
    B1 = 0.3*np.sin(lgrid)+0.2*np.cos(2*lgrid)
    if case == "Z":            # 34: zero pairing nearby, strength varies on the join
        Aval, A1 = 0.01, 0.7
        b = np.exp(B1)
    elif case == "I0":         # B4.4b: zero pairing, isodynamic join of order one
        Aval, A1 = 0.5*xi, 0.5
        b = np.exp(xi*B1)
    elif case == "IA":         # B4.4c: nonzero pairing, isodynamic join of order one
        Aval, A1 = 0.8, 0.3
        bj = np.sqrt(1.5-Aval**2/rho**2)    # H = 0 on the join: b^2 = c - A^2/rho^2
        b = bj*np.exp(xi*B1)
    base = {"a": np.ones(NL), "rho": rho, "b": b, "A": np.full(NL, Aval),
            "k": 1+0.4*np.cos(lgrid+0.3), "z": 0.2+0.3*np.sin(lgrid),
            "C": np.zeros(NL), "dp": np.zeros(NL), "XA": np.full(NL, A1)}
    base["t"] = ddl(rho)/rho
    base["q"] = -ddl(b)/b-base["t"]
    cache = {}

    def func(name):
        if name in cache:
            return cache[name]
        if name in base:
            val = base[name]
        elif name.startswith("T") and len(name) > 1:
            val = ddl(func(name[1:]))
        else:
            val = arbitrary(name)
        cache[name] = np.asarray(val, dtype=float)
        return cache[name]
    return [func(s.name) for s in syms]


def evalpoly(cfs, args, Dv):
    out = 0
    for p, f in enumerate(cfs):
        out = out+np.broadcast_to(f(*args), (NL,))*Dv**p
    return out


def slow_system(args, n):
    Dv = 1j*n
    lam = np.sqrt(1j*n)
    Wl = np.array([lam**wt for wt in weights])
    M = np.zeros((NL, 8, 8), complex)
    for i in range(8):
        for j in range(8):
            M[:, i, j] = evalpoly(lam_M[i][j], args, Dv)
    Mh = M*Wl[None, None, :]/Wl[None, :, None]
    C = np.zeros((NL, 8), complex)
    for j in range(8):
        C[:, j] = evalpoly(lam_C[j], args, Dv)
    C = C*Wl[None, :]/lam**5
    rows = [C]
    for i in range(5):
        nxt = ddl_c(rows[-1])+np.einsum("lj,ljk->lk", rows[-1], Mh)
        rows.append(nxt*lam**(dexp[i]-dexp[i+1]))
    Rm = np.stack(rows, axis=1)                 # (NL, 6, 8)
    M6, kap, rho_ = Rm[:, :, :6], Rm[:, :, 6], Rm[:, :, 7]
    smin = np.linalg.svd(M6, compute_uv=False)[:, -1]
    SW = -np.linalg.solve(M6, kap[..., None])[..., 0]
    SR = -np.linalg.solve(M6, rho_[..., None])[..., 0]
    sigma = np.stack([SW[:, 5], SR[:, 5]], axis=1)
    B = np.zeros((NL, 2, 2), complex)
    for r, idx in ((0, 6), (1, 7)):
        B[:, r, 0] = np.einsum("lj,lj->l", Mh[:, idx, :6], SW)+Mh[:, idx, 6]
        B[:, r, 1] = np.einsum("lj,lj->l", Mh[:, idx, :6], SR)+Mh[:, idx, 7]
    hrow = np.abs(Mh[:, 5, :]).max()     # Ph = 0: must vanish
    return sigma, B, smin, hrow, Mh


def cobs(sigma, B, i0, i1, scale=1.0):
    Psi = np.eye(2, dtype=complex)
    h = L/NL
    phis = []
    for i in range(i0, i1):
        phis.append(sigma[i] @ Psi/scale)
        k1 = B[i] @ Psi
        k2 = B[i+1] @ (Psi+h*k1)
        Psi = Psi+h/2*(k1+k2)
    Phi = np.array([[p[0], p[1], -1.0] for p in phis])
    return np.linalg.svd(Phi, compute_uv=False)[-1]/np.sqrt(len(phis))


def leading(args, i0, i1, scale=1.0):
    ex = {k: np.broadcast_to(f(*args), (NL,)).astype(float) for k, f in lam_x.items()}
    Fs = ex["H"]/ex["J"]
    A = args[[s.name for s in syms].index("A")]
    G = (ddl(Fs)+A*ex["m"]*Fs**2)/ex["Ip"]
    sig = np.stack([-G, -Fs], axis=1).astype(complex)
    B = np.zeros((NL, 2, 2), complex)
    B[:, 0, 0], B[:, 0, 1] = ex["pu"], ex["Ip"]
    return cobs(sig, B, i0, i1, scale), sig


def choose_arc(smin, length=150):
    best, start = -1, 0
    for i0 in range(0, NL-length-1):
        v = smin[i0:i0+length].min()
        if v > best:
            best, start = v, i0
    return start, start+length, best


print("case   xi      N        c_obs   lead   arc s_min  |sigma/scale|max  h-row(Ph) max")
for case, xis in (("Z", [None]), ("I0", [0.1, 0.03, 0.01]), ("IA", [0.1, 0.03, 0.01])):
    for xi in xis:
        args = make_data(case, xi)
        scale = 1.0 if xi is None else xi
        sig_ref, B_ref, smin_ref, _, _ = slow_system(args, 10**6)
        i0, i1, sm = choose_arc(smin_ref)
        lc, _ = leading(args, i0, i1, scale)
        for n in (30, 100, 1000, 10**4, 10**5, 10**6):
            sigma, B, smin, hrow, _ = slow_system(args, n)
            c = cobs(sigma, B, i0, i1, scale)
            print(f"{case:4s} {str(xi):6s} {n:8d}  {c:8.4f} {lc:7.4f}  {smin[i0:i1].min():8.2e}"
                  f"  {np.abs(sigma[i0:i1]/scale).max():8.3f}  {hrow:8.1e}", flush=True)
print(f"({time.time()-T0:.0f}s)")

# Resonance scan at zero pairing: n A oint I' / (2 pi) through integers; c_obs must be smooth.
args = make_data("I0", 0.03)
ex = {k: np.broadcast_to(f(*args), (NL,)).astype(float) for k, f in lam_x.items()}
Aval = 0.5*0.03
Itot = ex["Ip"].sum()*L/NL
sig_ref, B_ref, smin_ref, _, _ = slow_system(args, 10**6)
i0, i1, sm = choose_arc(smin_ref)
print("resonance scan (I0, xi=0.03): n, n A oint I'/(2pi), c_obs")
n_res = 2*np.pi/(Aval*Itot)
for mult in (40, 40.25, 40.5, 40.75, 41, 200, 200.5, 201):
    n = mult*n_res
    sigma, B, smin, _, _ = slow_system(args, n)
    print(f"  n={n:12.1f}  nAI/2pi={n*Aval*Itot/(2*np.pi):8.3f}  c_obs={cobs(sigma, B, i0, i1, 0.03):.5f}")
print(f"ARC_NUMERIC DONE ({time.time()-T0:.0f}s)")

# Negative control: on an arc, make F_1 = H_1/J_1 a Moebius function of the clock tau (k chosen
# as rho B1' (tau - tau_c) times a constant there, blended into a positive k elsewhere).
# Lemma M's hypothesis fails on that arc, so c_obs must collapse (to the size of the O(xi) and
# 1/Lambda corrections and of the blend), while the same arc with the generic k keeps c_obs ~ 0.7.
print("negative control (I0, Moebius F_1 on the arc [3.3, 4.3]):")
lc_, half = 3.8, 0.5
wbump = np.exp(-((lgrid-lc_)/1.0)**10)
arc = np.where(np.abs(lgrid-lc_) <= half)[0]
j0, j1 = arc[0], arc[-1]+1
for xi in (0.03, 0.01, 0.003):
    B1 = 0.3*np.sin(lgrid)+0.2*np.cos(2*lgrid)
    b = np.exp(xi*B1)
    rho = 2+0.6*np.cos(lgrid)+0.2*np.sin(2*lgrid)
    Ip_ = 1/(b*rho**2)
    tau = np.cumsum(Ip_)*L/NL
    tau_c = tau[np.argmin(np.abs(lgrid-lc_))]-3.0
    kmob = -rho*ddl(B1)*(tau-tau_c)/3.0
    kdef = 1+0.4*np.cos(lgrid+0.3)
    kk = wbump*kmob+(1-wbump)*kdef
    assert kk[j0:j1].min() > 0.2
    for label, kv in (("Moebius", kk), ("generic", kdef)):
        args = make_data("I0", xi)
        args[[s_.name for s_ in syms].index("k")] = kv
        # T-derivatives of k must follow the new k
        for idx_, s_ in enumerate(syms):
            nm = s_.name
            if nm.endswith("k") and set(nm[:-1]) <= {"T"} and nm != "k":
                f_ = kv
                for _ in range(len(nm)-1):
                    f_ = ddl(f_)
                args[idx_] = f_
        res = []
        for n in (10**3, 10**5):
            sigma, B, smin, _, _ = slow_system(args, n)
            res.append(cobs(sigma, B, j0, j1, xi))
        lcv, _ = leading(args, j0, j1, xi)
        print(f"  xi={xi:6.3f} {label:8s} c_obs(N=1e3)={res[0]:.5f} c_obs(N=1e5)={res[1]:.5f}"
              f" lead={lcv:.5f} arc s_min={smin[j0:j1].min():.2e}")
print(f"NEGATIVE CONTROL DONE ({time.time()-T0:.0f}s)")

# Lemma 3 input: det(rows on (Y,s,W)) / det(rows on (Y,s,h)) -> G at finite N (F6), uniformly
# after dividing by xi in the isodynamic cases.  Report sup over the good set {s_min >= 1e-2} of
# |ratio - G| / xi^j and of |G|/xi^j.


def det_ratio(args, n):
    Dv = 1j*n
    lam = np.sqrt(1j*n)
    Wl = np.array([lam**wt for wt in weights])
    M = np.zeros((NL, 8, 8), complex)
    for i in range(8):
        for j in range(8):
            M[:, i, j] = evalpoly(lam_M[i][j], args, Dv)
    Mh = M*Wl[None, None, :]/Wl[None, :, None]
    C = np.zeros((NL, 8), complex)
    for j in range(8):
        C[:, j] = evalpoly(lam_C[j], args, Dv)
    rows = [C*Wl[None, :]/lam**5]
    for i in range(5):
        nxt = ddl_c(rows[-1])+np.einsum("lj,ljk->lk", rows[-1], Mh)
        rows.append(nxt*lam**(dexp[i]-dexp[i+1]))
    Rm = np.stack(rows, axis=1)
    dh = np.linalg.det(Rm[:, :, [0, 1, 2, 3, 4, 5]])
    dw = np.linalg.det(Rm[:, :, [0, 1, 2, 3, 4, 6]])
    smin = np.linalg.svd(Rm[:, :, :6], compute_uv=False)[:, -1]
    return dw/dh, smin


print("Lemma 3 input: sup_good |det_W/det_h - G|/xi^j  and  sup |G|/xi^j")
for case, xi in (("Z", None), ("I0", 0.03), ("I0", 0.003), ("IA", 0.03), ("IA", 0.003)):
    args = make_data(case, xi)
    scale = 1.0 if xi is None else xi
    ex = {k: np.broadcast_to(f(*args), (NL,)).astype(float) for k, f in lam_x.items()}
    Fs = ex["H"]/ex["J"]
    A = args[[s_.name for s_ in syms].index("A")]
    G = (ddl(Fs)+A*ex["m"]*Fs**2)/ex["Ip"]
    out = []
    for n in (10**2, 10**3, 10**4, 10**5):
        ratio, smin = det_ratio(args, n)
        good = smin >= 1e-2
        out.append(np.abs(ratio-G)[good].max()/scale)
    print(f"  {case:3s} xi={str(xi):6s} err(N=1e2..1e5) = " + " ".join(f"{v:.2e}" for v in out)
          + f"   sup|G|/xi^j = {np.abs(G).max()/scale:.3f}")
print(f"LEMMA3 CHECK DONE ({time.time()-T0:.0f}s)")
