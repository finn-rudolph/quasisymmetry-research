"""M294. Validate my free-axis engine against X162's ACCEPTED cartesian.py (b29712d1) at n != 0.

My engine with symbolic n (freen.py -> free0_rows_n.json: general beta constants, f_m free functions, sigma a
variable) is mapped into X162's ring:
    sigma -> -x/n,  n -> nu,  (log k)^(i+1) = P_i(mine) -> D^i (p - x),  tau^(i) -> D^i (Y + I2 - n/k^2),
    beta -> X162's particular beta (variable transform, no pairs), f_m^(j) -> D^j f_m with X162's solved f_m.
Then every terminal coefficient c_i^(m), m = 2, 3, 4, must equal X162's (exactly, in X162's ring), including
c_1^(m) = 0 (X162 solves f_m from it).  X162's recurrence is replayed from its own functions (data, D, R, coeff,
convolution, red) with the body of its raw(); nothing of mine enters that side.
Agreement for symbolic n != 0 of polynomials in n means my rows are right as polynomials, hence also at n = 0.
"""
import json
import sys
from flint import fmpq_mpoly_ctx, fmpq_mpoly

sys.path.insert(0, "swarm/X162")
import cartesian as C  # noqa: E402

# ---- X162's recurrence (body of cartesian.raw, plateau=False), keeping X and the terminal polynomials
S, beta, I, G, om = C.data(4, False)
zero, one = C.zero, C.one
u, v, k, ki, n, ni, x, q, tau = C.u, C.v, C.k, C.ki, C.n, C.ni, C.x, C.q, C.tau
X, V, Xu, Xv, rot = {}, {0: (zero, zero, one)}, {}, {}, {}


def put(m, N, L, T):
    X[m] = (N, L, T)
    Xu[m] = tuple(f.derivative("u") for f in X[m])
    Xv[m] = tuple(f.derivative("v") for f in X[m])
    rot[m] = tuple(C.R(f) for f in X[m])
    frame = (k*T - tau*L, tau*N, -k*N)
    V[m] = tuple(C.red(C.D(f) + h + sum((a*rot[m - i][j] for i, a in om.items() if m - i in rot), zero))
                 for j, (f, h) in enumerate(zip(X[m], frame)))


def euler(m):
    return C.red(sum((i*C.dot(val, V[m - i]) for i, val in X.items() if m - i in V), zero)
                 - q*C.convolution(S, beta, m - 2))


def angular(m):
    return C.red(sum((C.dot(val, V[m - i]) for i, val in rot.items() if m - i in V), zero)
                 - C.convolution(S, I, m))


def longitudinal(m):
    return C.red(sum((C.dot(val, V[m - i]) for i, val in V.items() if m - i in V), zero)
                 - sum((a*(angular(m - i) + C.convolution(S, I, m - i)) for i, a in om.items() if i <= m), zero)
                 - C.convolution(S, G, m))


def jac(m):
    return C.red(sum((C.volume(A, B, V[m + 2 - i - j]) for i, A in Xu.items() for j, B in Xv.items()
                      if m + 2 - i - j in V), zero) - S[m])


def terminal(m):
    f = C.red(angular(m + 1) - C.R(euler(m + 1))/(m + 1))
    h, rem = divmod(f, q)
    assert not rem
    return h


put(1, u*ki, k*(v - x*ni*u), zero)
fsol, hs = {}, {}
for m in range(2, 5):
    T = -euler(m)/m
    put(m, zero, zero, T)
    N = C.red(ki*longitudinal(m)/2)
    put(m, N, zero, T)
    L = C.red(-k*jac(m - 1)).integral("v")
    put(m, N, L, T)
    f = C.red(ki*ni*C.coeff(terminal(m), m - 1, 1)*(m + 1)/(m*(m - 1)))
    put(m, N, L + u**m*f, T)
    fsol[m] = f
    hs[m] = terminal(m)
    assert C.coeff(hs[m], m - 1, 1) == 0
print("X162 recurrence replayed; f_2, f_3, f_4 solved by X162 (terms):", {m: len(f) for m, f in fsol.items()})

# ---- my rows
d = json.load(open("scratch/M294_ref/free0_rows_n.json"))
names = d.pop("names")
ring = fmpq_mpoly_ctx.get(names)
mine = {key: fmpq_mpoly(val, ring) for key, val in d.items()}
maxP = max(int(s[1:]) for key in mine for s, e in zip(names, mine[key].degrees()) if e > 0 and s[0] == "P" and s[1:].isdigit())
maxT = max(int(s[1:]) for key in mine for s, e in zip(names, mine[key].degrees()) if e > 0 and s[0] == "T" and s[1:].isdigit())
print("my rows read P up to", maxP, "and T up to", maxT)
used_all = {s for key in mine for s, e in zip(names, mine[key].degrees()) if e > 0}
img = {}
cur = C.g["P0"] - x
for i in range(maxP + 1):
    img[f"P{i}"] = cur
    cur = C.red(C.D(cur))
cur = tau
for i in range(maxT + 1):
    img[f"T{i}"] = cur
    cur = C.red(C.D(cur))
for m in (2, 3, 4):
    depth = max(len(s) - 2 for s in used_all if s.startswith(f"F{m}"))
    print(f"f_{m}: derivatives up to order {depth} occur")
    cur = fsol[m]
    for j in range(depth + 1):
        img[f"F{m}" + "p"*j] = cur
        if j < depth:
            cur = C.red(C.D(cur))
img.update({"u": u, "v": v, "k": k, "ki": ki, "sg": -x*ni, "n": n, "SGP": zero})
bc = lambda dd, j: C.coeff(beta[dd], dd, j)
img.update({"B10": bc(1, 0), "B01": bc(1, 1),
            "B2c": (bc(2, 0) - bc(2, 2))/2, "B2d": bc(2, 1)/2, "B2m": (bc(2, 0) + bc(2, 2))/2,
            "B30": bc(3, 0), "B21": bc(3, 1), "B12": bc(3, 2), "B03": bc(3, 3)})
for s in names:
    if s not in img:
        if s in C.g:
            img[s] = C.g[s]
        else:
            img[s] = zero          # must not occur in the rows
used = {s for key in mine for s, e in zip(names, mine[key].degrees()) if e > 0}
missing = [s for s in used if s not in C.g and s not in ("sg", "n", "SGP") and not s.startswith(("P", "T", "F", "B"))]
assert not missing, missing
assert all(s in img for s in used)
vals = [img[s] for s in names]
bad = 0
for m in (2, 3, 4):
    for i in range(m):
        ref = C.coeff(hs[m], m - 1, i)
        got = C.red(mine[f"c{m}{i}"].compose(*vals))
        ok = (got - ref) == 0
        bad += not ok
        print(f"c_{i}^({m}): mine mapped {len(got)} terms, X162 {len(ref)} terms:", "AGREE" if ok else "DIFFER")
assert not bad
print("PASS: my free-axis engine (symbolic n) = X162's cartesian.py for all nine terminal coefficients, m = 2, 3, 4")
