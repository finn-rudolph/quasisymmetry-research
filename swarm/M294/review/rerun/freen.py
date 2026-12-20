"""M294. freen.py = free0.py with SYMBOLIC n (omega = n + j2 q) and pp free, for the comparison with X162's
ACCEPTED cartesian.py at n != 0 (xcheck_x162.py).  Polynomial in n: no division by n.  Free axis as in free0.py.

free0.py docstring follows (n = 0 there):

Own code. Equations: X162 disk.md sections 1 and 3 (b29712d1): position map X = sum_m X_m in the Frenet frame
(N, L, T) of the axis, W = (D + omega R) X, S = (G + omega I)/b^2, covector residual
P_i = W.X_i - S (beta z_i + (I/q) (Jz)_i), Euler E = z.P, angular E_th = Jz.P, longitudinal W.X_l - S G,
determinant det(X_u, X_v, W) - S.  At shape degree m: tangent from [E]_m (pivot m), normal from the longitudinal
equation (pivot -2k), binormal v-derivative from the determinant (pivot 1/k), free term f_m(l) u^m L.
Terminal polynomial h_m = [E_th - R E/(m+1)]_{m+1} / q = sum_i c_i u^(m-1-i) v^i (degree m-1).
No division by n anywhere: n = 0, omega = j2 q (j4 does not enter shape degree <= 4).

Axis data: k = exp(int P0), P_i = D^i P0, T_i = D^i tau, sigma = sg.  First pass: D sg = SGP free, to show that
terminal(1) is the degree-1 curl pairing.  Then D sg = 2 (I2 - tau)/k^2 (that pairing at n = 0, X166 (1)).
beta_1, beta_2 (with its angular mean B2m q), beta_3: CONSTANT by default (the radial equation through degree 3
forces this at n = 0: radial0.py); with argument 'betafun' they are functions of l.
b through degree 4: constants (QS); with 'b3fun' the cubic coefficients of b are functions of l.
pp = p_psi(0) = 0 (forced by the degree-1 radial equation).

Writes the terminal coefficients c_i^(m), m = 2..4, to free0_rows[_tags].json (strings over Q).
"""
import json
import sys
from flint import fmpq_mpoly_ctx

BETAFUN = False
B3FUN = False
TAG = "_n"
LEV = 10
axis = ["P", "T"]
funs = ["F2", "F3", "F4"]
bnames = ["B10", "B01", "B2c", "B2d", "B2m", "B30", "B21", "B12", "B03"]
b3names = ["c30", "c21", "c12", "c03"]
if BETAFUN:
    funs += bnames
if B3FUN:
    funs += b3names
jets = [f"{a}{i}" for a in axis for i in range(LEV + 1)] + [f + "p"*i for f in funs for i in range(LEV + 1)]
consts = "b20 b11 b02 e40 e31 e22 e13 e04 I2 I4 pp pp2 j2 SGP n".split()
if not BETAFUN:
    consts += bnames
if not B3FUN:
    consts += b3names
names = "u v k ki sg".split() + jets + consts
ring = fmpq_mpoly_ctx.get(names)
g = dict(zip(names, ring.gens()))
zero, one = ring.constant(0), ring.constant(1)
u, v, k, ki, sg = (g[s] for s in "u v k ki sg".split())
q = u*u + v*v
tau = g["T0"]
rates = {"k": k*g["P0"], "ki": -ki*g["P0"], "sg": g["SGP"]}
for a in axis:
    for i in range(LEV):
        rates[f"{a}{i}"] = g[f"{a}{i+1}"]
for f in funs:
    for i in range(LEV):
        rates[f + "p"*i] = g[f + "p"*(i + 1)]
TOPS = [f"{a}{LEV}" for a in axis] + [f + "p"*LEV for f in funs]


def red(f):
    return f % (k*ki - 1)


def D(f):
    deg = dict(zip(names, f.degrees()))
    assert all(deg[s] <= 0 for s in TOPS), "derivative depth exhausted"
    out = zero
    for s, r in rates.items():
        if deg[s] > 0:
            out += f.derivative(s)*r
    return red(out)


def R(f):
    return u*f.derivative("v") - v*f.derivative("u")


def hom(f, m):
    """homogeneous part of degree m in (u, v)."""
    out = zero
    for e, c in zip(f.monoms(), f.coeffs()):
        if e[0] + e[1] == m:
            mon = one
            for s, ei in zip(names, e):
                if ei:
                    mon *= g[s]**ei
            out += c*mon
    return out


def coeff(f, m, j):
    """coefficient of u^(m-j) v^j in the homogeneous polynomial f of degree m."""
    out = zero
    for e, c in zip(f.monoms(), f.coeffs()):
        assert e[0] + e[1] == m
        if e[0] == m - j and e[1] == j:
            mon = one
            for s, ei in zip(names[2:], e[2:]):
                if ei:
                    mon *= g[s]**ei
            out += c*mon
    return out


def conv(s, t, m):
    return red(sum((a*t[m - i] for i, a in s.items() if m - i in t), zero))


# ---- strength, S, G, I, omega, beta
top = 4
b = {0: one, 1: u}
for m, pre in zip(range(2, top + 1), "bce"):
    b[m] = sum((u**(m - i)*v**i*g[f"{pre}{m-i}{i}"] for i in range(m + 1)), zero)
inv = {m: zero for m in range(top + 1)}     # 1/b^2 = sum_j (-1)^j (j+1) U^j, U = b - 1
inv[0] = one
pw = {0: one}
for j in range(1, top + 1):
    pw = {i: conv(pw, {a: b[a] for a in range(1, top + 1)}, i) for i in range(j, top + 1)}
    for i, z in pw.items():
        inv[i] += (-1)**j*(j + 1)*z
b2 = {i: conv(b, b, i) for i in range(top + 1)}
assert all(conv(b2, inv, i) == (one if i == 0 else zero) for i in range(top + 1))

j2, I2, I4, pp2, pp, n = g["j2"], g["I2"], g["I4"], g["pp2"], g["pp"], g["n"]
om = {0: n, 2: j2*q}
Ifun = {2: I2*q, 4: I4*q*q}
# H = G + omega I; H_psi = -p_psi <S>_theta + omega_psi I (psi = q/2), p_psi = pp2 q + ... (pp = 0):
# H = 1 + h4 q^2 + ..., H_psi = 4 h4 q = -pp2 q + 2 j2 I2 q.  Degree 6 of H is not read at shape degree <= 4.
H = {0: one, 2: -pp*q/2}
s2_ = conv(inv, H, 2)
mean2 = (coeff(s2_, 2, 0) + coeff(s2_, 2, 2))/2          # <S_2> at unit radius (theta-mean of u^2, v^2 is 1/2)
H[4] = (2*j2*I2 - pp*mean2 - pp2)*q*q/4
S = {j: conv(inv, H, j) for j in range(top + 1)}
G = {i: red(h - conv(om, Ifun, i)) for i, h in H.items()}
beta = {1: g["B10"]*u + g["B01"]*v, 2: g["B2c"]*(u*u - v*v) + 2*g["B2d"]*u*v + g["B2m"]*q,
        3: g["B30"]*u**3 + g["B21"]*u*u*v + g["B12"]*u*v*v + g["B03"]*v**3}


def dot(A, B):
    return sum((a*c for a, c in zip(A, B)), zero)


def vol(A, B, C):
    a1, a2, a3 = A
    b1, b2_, b3 = B
    return dot((a2*b3 - a3*b2_, a3*b1 - a1*b3, a1*b2_ - a2*b1), C)


X, W, Xu, Xv, Xr = {}, {0: (zero, zero, one)}, {}, {}, {}


def put(m, comp):
    X[m] = comp
    Xu[m] = tuple(f.derivative("u") for f in comp)
    Xv[m] = tuple(f.derivative("v") for f in comp)
    Xr[m] = tuple(R(f) for f in comp)
    Nc, Lc, Tc = comp
    # components in (N, L, T), L = T x N:  N' = -k T + tau L, L' = -tau N, T' = k N
    frame = (k*Tc - tau*Lc, tau*Nc, -k*Nc)
    W[m] = tuple(red(D(f) + h + sum((a*Xr[m - i][j] for i, a in om.items() if m - i in Xr), zero))
                 for j, (f, h) in enumerate(zip(comp, frame)))


def euler(m):
    return red(sum((i*dot(Xi, W[m - i]) for i, Xi in X.items() if m - i in W), zero) - q*conv(S, beta, m - 2))


def angular(m):
    return red(sum((dot(Xi, W[m - i]) for i, Xi in Xr.items() if m - i in W), zero) - conv(S, Ifun, m))


def longitudinal(m):
    ww = sum((dot(W[i], W[m - i]) for i in W if m - i in W), zero)
    wth = {j: angular(j) + conv(S, Ifun, j) for j in range(m + 1)}
    return red(ww - sum((a*wth[m - i] for i, a in om.items() if m - i >= 0), zero) - conv(S, G, m))


def jac(m):
    return red(sum((vol(A, B, W[m + 2 - i - j]) for i, A in Xu.items() for j, B in Xv.items()
                    if m + 2 - i - j in W), zero) - S[m])


def terminal(m):
    f = red(angular(m + 1) - R(euler(m + 1))/(m + 1))
    h, rem = divmod(f, q)
    assert rem == 0
    assert hom(h, m - 1) == h
    return h


# ---- degree one with D sigma = SGP free
put(1, (u*ki, k*(sg*u + v), zero))
assert euler(1) == 0 and longitudinal(1) == 0 and jac(0) == 0, (euler(1), longitudinal(1), jac(0))
h1 = terminal(1)
pairing = 2*tau + k*k*g["SGP"] + n*(ki*ki + k*k*(1 + sg*sg)) - 2*I2
assert red(2*h1 - pairing) == 0
print("terminal(1) = (2 tau + k^2 D sigma - 2 I2)/2 :", h1, " CHECKED")
# ---- now impose the pairing and restart
rates["sg"] = 2*(I2 - tau)*ki**2 - n*(ki**4 + 1 + sg*sg)
X.clear(); Xu.clear(); Xv.clear(); Xr.clear()
W.clear(); W[0] = (zero, zero, one)
put(1, (u*ki, k*(sg*u + v), zero))
assert terminal(1) == 0
rows = {}
for m in range(2, top + 1):
    T_ = red(-euler(m)/m)
    put(m, (zero, zero, T_))
    N_ = red(ki*longitudinal(m)/2)
    put(m, (N_, zero, T_))
    L_ = red(-k*jac(m - 1)).integral("v")
    put(m, (N_, L_ + u**m*g[f"F{m}"], T_))
    assert euler(m) == 0 and longitudinal(m) == 0 and jac(m - 1) == 0
    h = terminal(m)
    for i in range(m):
        c = coeff(h, m - 1, i)
        assert c.derivative("SGP") == 0
        rows[f"c{m}{i}"] = c
        deg = dict(zip(names, c.degrees()))
        used = [s for s in jets + consts if deg[s] > 0]
        print(f"m={m} c_{i}: {len(c)} terms; reads: {used}")
json.dump({"names": names, **{key: str(val) for key, val in rows.items()}},
          open(f"scratch/M294_ref/free0_rows{TAG}.json", "w"), indent=0)
print("PASS free-axis n = 0 rows written", TAG)
