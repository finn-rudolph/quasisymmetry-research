"""M299 referee. Step T2 (proof.md (4.1)) and the leading balance of T1, on X87's stratum rows, own Laurent engine.

Place over z = e^{i phi} -> infinity (eps = +1) or 0 (eps = -1):  zeta = K + eps i S - A,  zeta' = 2 eps i (w+n) zeta,
    w = eps i / l + a0 + a1 l + ... ,   zeta = z0 l^-2 E(l),  E' = 2 eps i (n + a0 + a1 l + ...) E,  E(0) = 1,
    K = A + (zeta + e^2/zeta)/2,  S = -eps i (zeta - e^2/zeta)/2.
E is built by its recursion (no exponential).  usage: t2_check.py EPS [balance]
  balance: z0 symbolic; print [l^-4] Q2 (must force z0 = 8 e^2).
  default: z0 = 8 e^2; eliminate b02 by [l^-2]Q2 and a2 by [l^-1]Q2, print the C32 and Q3 coefficients.
"""
import sys, pickle, time
sys.path.insert(0, "swarm/M299/review")
from flint import fmpq
from laurent import Coef, Ser

EPS = int(sys.argv[1])
BAL = "balance" in sys.argv[2:]
NA = 8
CONSTS = "b20 b11 b02 pp c30 c21 c12 c03 j2 I2 I4".split()
names = ["i", "Ei", "z0i", "A", "n", "ni", "z0"] + CONSTS + [f"a{j}" for j in range(NA)]
C = Coef(names, lambda g: [g["i"] ** 2 + 1, g["Ei"] * g["A"] ** 2 - g["Ei"] - 1, g["n"] * g["ni"] - 1,
                           g["z0"] * g["z0i"] - 1])
g = C.g
I, A, n, ni, Ei = g["i"], g["A"], g["n"], g["ni"], g["Ei"]
e2 = A * A - 1
ei = EPS * I
a = [g[f"a{j}"] for j in range(NA)]
t0 = time.time()
PREC = NA  # w known through l^(NA-1)
w = Ser(C, -1, [ei] + a, NA)
# E: (j+1) E_{j+1} = 2 eps i sum_{m<=j} c_m E_{j-m}, c_0 = n + a0, c_m = a_m
cc = [n + a[0]] + a[1:]
E = [C.one]
NE = NA + 3
for j in range(NE - 1):
    acc = C.zero
    for m in range(j + 1):
        if m < len(cc):
            acc += cc[m] * E[j - m]
    E.append(C.red(2 * ei * acc * fmpq(1, j + 1)))
Es = Ser(C, 0, E, min(NE, NA + 1))  # E_j for j <= NA needs a_{j-1} only
z0 = g["z0"] if BAL else 8 * e2
z0inv = g["z0i"] if BAL else Ei / 8
zeta = Es.shift(-2).scale(z0)
zinv = Es.inv(C.one).shift(2).scale(z0inv)
K = (zeta + zinv.scale(e2)).scale(fmpq(1, 2)) + A
Sx = (zeta - zinv.scale(e2)).scale(-ei * fmpq(1, 2))
# check the ODEs and the conic
chk1 = K.D() + (Sx * (w + n)).scale(C.ctx.constant(2))
chk2 = Sx.D() - ((K - A) * (w + n)).scale(C.ctx.constant(2))
chk3 = Sx * Sx + K * K - K.scale(2 * A) + 1
for nm, s_ in (("DK+2S(w+n)", chk1), ("DS-2(K-A)(w+n)", chk2), ("S^2+K^2-2AK+1", chk3)):
    assert all(c == 0 for c in s_.cf), nm
print(f"series built, ODEs and conic hold through l^{chk1.prec-1}, l^{chk2.prec-1}, l^{chk3.prec-1}", flush=True)
Kinv = K.inv(z0inv * 2 if not BAL else 2 * g["z0i"])
wj = [w]
for j in range(6):
    wj.append(wj[-1].D())

d = pickle.load(open("swarm/M299/review/x87_stratum.pkl", "rb"))
cacheK = {}


def Kpow(m):
    if m not in cacheK:
        cacheK[m] = (K ** m) if m >= 0 else (Kinv ** (-m))
    return cacheK[m]


def expand(nm):
    rnames, dct = d[nm]
    total = None
    cache = {}
    for mon, cf in dct.items():
        md = {v: int(e) for v, e in zip(rnames, mon) if int(e)}
        kp = md.pop("k", 0) - md.pop("L", 0)
        assert kp % 2 == 0
        coef = C.ctx.constant(fmpq(int(cf.p), int(cf.q)))
        ser = Kpow(kp // 2)
        for v, e in md.items():
            if v == "S":
                key = ("S", e)
                if key not in cache:
                    cache[key] = Sx ** e
                ser = ser * cache[key]
            elif v.startswith("w"):
                key = (v, e)
                if key not in cache:
                    cache[key] = wj[int(v[1:])] ** e
                ser = ser * cache[key]
            elif v == "nu":
                coef = coef * n**e
            elif v == "ni":
                coef = coef * ni**e
            else:
                coef = coef * g[v] ** e
        term = ser.scale(C.red(coef))
        total = term if total is None else total + term
    return total


rows = {nm: expand(nm) for nm in ("Q2", "C32", "Q3")}
for nm, s_ in rows.items():
    print(f"{nm}: series from l^{s_.val}, known below l^{s_.prec}  ({time.time()-t0:.1f} s)", flush=True)


def lowest(s_, upto):
    out = []
    for j in range(s_.val, upto + 1):
        out.append((j, s_.coeff(j)))
    return out


Q2, C32, Q3 = rows["Q2"], rows["C32"], rows["Q3"]
if BAL:
    for j, c in lowest(Q2, -4):
        print(f"[l^{j}] Q2 =", c)
    sys.exit(0)

q = {j: Q2.coeff(j) for j in range(Q2.val, 0)}
for j in sorted(q):
    print(f"[l^{j}] Q2 = {q[j] if len(q[j]) < 12 else str(len(q[j])) + ' terms'}", flush=True)
assert all(q[j] == 0 for j in q if j < -2), "Q2 below l^-2 not zero"


def coeff_in(f, var, deg):
    i = names.index(var)
    out = {}
    for mon, cf in f.to_dict().items():
        if mon[i] == deg:
            m = list(mon)
            m[i] = 0
            out[tuple(m)] = cf
    return C.ctx.from_dict(out)


def subst(f, var, val):
    i = names.index(var)
    acc = C.zero
    for mon, cf in f.to_dict().items():
        m = list(mon)
        e = m[i]
        m[i] = 0
        acc += C.ctx.from_dict({tuple(m): cf}) * val**e
    return C.red(acc)


# [l^-2]Q2 is linear in b02 with coefficient -8 e^2 n^2 ?
cb = coeff_in(q[-2], "b02", 1)
print("coefficient of b02 in [l^-2]Q2:", cb, "| = -8 e^2 n^2:", C.red(cb + 8 * e2 * n * n) == 0)
assert f"{q[-2].degrees()[names.index('b02')]}" == "1"
b02v = C.red(-(q[-2] - cb * g["b02"]) * (-Ei * ni * ni * fmpq(1, 8)))
ca2 = coeff_in(q[-1], "a2", 1)
print("coefficient of a2 in [l^-1]Q2:", ca2, flush=True)
assert q[-1].degrees()[names.index("a2")] == 1
# invert ca2 = c * eps i * e^2 * (1/n^0)
ratio = None
for cnd in [fmpq(64, 9), fmpq(-64, 9)]:
    if C.red(ca2 - cnd * ei * e2) == 0:
        ratio = cnd
assert ratio is not None
ca2inv = C.red(-ei * Ei / ratio)  # 1/(r eps i e^2) = -eps i Ei / r
assert C.red(ca2 * ca2inv - 1) == 0
rest = C.red(q[-1] - ca2 * g["a2"])
a2v = C.red(-rest * ca2inv)
# substitute b02 first into a2v (a2v may contain b02)
a2v = subst(a2v, "b02", b02v)


def elim(f):
    f = subst(f, "b02", b02v)
    f = subst(f, "a2", a2v)
    return f


for nm, s_, top in (("C32", C32, -5), ("Q3", Q3, -6)):
    for j in range(s_.val, top + 1):
        c = s_.coeff(j)
        ce = elim(c)
        used = [v for v in names if ce.degrees()[names.index(v)] > 0]
        print(f"[l^{j}] {nm}: raw {len(c)} terms; after b02, a2 eliminated: {ce}   (uses {used})", flush=True)

# the identity (4.1) as written in proof.md (for eps = +1; for eps = -1 its image i -> -i)
lhs = C32.coeff(-5)
mu = C.red(ei * e2 * (6 * a[0] + 7 * n) * ni)
idt = C.red(lhs - e2 * ni * q[-1] - mu * q[-2] - 12 * ei * A * e2)
print("(4.1) (with i -> eps i) holds identically:", idt == 0)
lhs3 = Q3.coeff(-6)
mu3 = C.red(12 * e2 * (4 * a[0] + 3 * n) * ni)
idt3 = C.red(lhs3 + 6 * ei * e2 * ni * q[-1] - mu3 * q[-2] - 72 * A * e2)
print("Q3 analogue (with i -> eps i) holds identically:", idt3 == 0)
print(f"done ({time.time()-t0:.1f} s)")
