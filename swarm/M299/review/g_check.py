"""M299 referee. Proposition G (proof.md (6.1)) on X87's general rows (review/x87_general.pkl), own Laurent engine.

K = l^-2 (kap0 + kap1 l + ...), x = x0 + x1 l + x2 l^2 + ...  (x regular, double pole of K).
usage: g_check.py A    : x1, x2 free: lowest coefficients of Q2 (Y's double pole)
       g_check.py B    : x1 = x0^2+n^2, x2 = x0 x1 + n y/kap0  (Y = y/l + ...): [l^-4]Q2
       g_check.py C    : and kap0 = -4(1+y^2): the identity (6.1), and the elimination
"""
import sys, pickle, time
sys.path.insert(0, "swarm/M299/review")
from flint import fmpq
from laurent import Coef, Ser

STAGE = sys.argv[1]
NK, NX = 8, 9
CONSTS = "b20 b11 b02 pp c30 c21 c12 c03 j2 I2 I4".split()
names = ["kap0i", "ti", "ni", "kap0", "y", "n"] + [f"kap{j}" for j in range(1, NK)] + [f"x{j}" for j in range(NX)] + CONSTS
C = Coef(names, lambda g: [g["kap0"] * g["kap0i"] - 1, g["ti"] * g["y"] ** 2 + g["ti"] - 1, g["n"] * g["ni"] - 1])
g = C.g
n, ni, y, ti = g["n"], g["ni"], g["y"], g["ti"]
t0 = time.time()
kap = [g["kap0"]] + [g[f"kap{j}"] for j in range(1, NK)]
xs = [g[f"x{j}"] for j in range(NX)]
kap0i = g["kap0i"]
if STAGE in "BC":
    xs[1] = n * n + xs[0] ** 2
    xs[2] = C.red(xs[0] * xs[1] + n * y * kap0i)
if STAGE == "C":
    kap[0] = C.red(-4 * (1 + y * y))
    kap0i = C.red(-ti * fmpq(1, 4))
    xs[2] = C.red(xs[0] * xs[1] + n * y * kap0i)
    assert C.red(kap[0] * kap0i - 1) == 0
Kb = Ser(C, 0, kap, NK)
K = Kb.shift(-2)
h = Kb.inv(kap0i).shift(2)
x = Ser(C, 0, xs, NX)
xj = [x]
hj = [h]
for j in range(7):
    xj.append(xj[-1].D())
    hj.append(hj[-1].D())
# Riccati check: Y = K/(2n) (x' - x^2 - n^2 (1 - h^2)); report its leading terms
Y = (K * (xj[1] - x * x - (Ser.const(C, C.one, 10**9) - h * h).scale(n * n))).scale(ni * fmpq(1, 2))
print("Y from l^%d:" % Y.val, [str(Y.coeff(j)) if len(Y.coeff(j)) < 8 else f"{len(Y.coeff(j))} terms" for j in range(Y.val, -0)],
      flush=True)
d = pickle.load(open("swarm/M299/review/x87_general.pkl", "rb"))
cacheP = {}


def Kp(m):
    if m not in cacheP:
        cacheP[m] = K**m if m >= 0 else h ** (-m)
    return cacheP[m]


def expand(nm):
    rnames, dct = d[nm]
    total, cache = None, {}
    for mon, cf in dct.items():
        md = {v: int(e) for v, e in zip(rnames, mon) if int(e)}
        kp = md.pop("k", 0) - md.pop("L", 0)
        assert kp % 2 == 0
        coef = C.ctx.constant(fmpq(int(cf.p), int(cf.q)))
        ser = Kp(kp // 2)
        for v, e in md.items():
            if v[0] in "Xh" and v[1:].isdigit():
                key = (v, e)
                if key not in cache:
                    base = xj[int(v[1:])] if v[0] == "X" else hj[int(v[1:])]
                    cache[key] = base**e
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


Q2 = expand("Q2")
print(f"Q2 from l^{Q2.val}, known below l^{Q2.prec} ({time.time()-t0:.1f} s)", flush=True)


def show(f):
    s = str(f)
    return s if len(s) < 300 else f"<{len(f)} terms>"


def first_nonzero(s_, upto):
    for j in range(s_.val, upto + 1):
        c = s_.coeff(j)
        if c != 0:
            return j, c
    return None, None


if STAGE == "A":
    for j in range(Q2.val, Q2.val + 3):
        print(f"[l^{j}] Q2 =", show(Q2.coeff(j)))
    Y2 = Y.coeff(-2)
    j, c = first_nonzero(Q2, 0)
    print("lowest Q2 coefficient at l^%d; equals 16 Y_{-2}^2:" % j, C.red(c - 16 * Y2 * Y2) == 0)
    sys.exit(0)
if STAGE == "B":
    for j in range(Q2.val, -3):
        print(f"[l^{j}] Q2 =", show(Q2.coeff(j)))
    c = Q2.coeff(-4)
    print("[l^-4]Q2 - (2/3)(kap0 + 4(1+y^2)) == 0:", C.red(c - fmpq(2, 3) * (g["kap0"] + 4 * (1 + y * y))) == 0)
    sys.exit(0)

C32 = expand("C32")
Q3 = expand("Q3")
print(f"C32 from l^{C32.val}, known below l^{C32.prec}; Q3 from l^{Q3.val}, below l^{Q3.prec} ({time.time()-t0:.1f} s)",
      flush=True)
q = {j: Q2.coeff(j) for j in range(Q2.val, 0)}
for j in sorted(q):
    print(f"[l^{j}] Q2 = {show(q[j])}")
for j in range(C32.val, -5):
    print(f"[l^{j}] C32 = {show(C32.coeff(j))}")
E2, E3 = q[-2], q[-1]
# (6.1)
lhs = C32.coeff(-5)
idt = C.red(lhs + (1 + y * y) * ni * E3 - (3 * kap[1] + 4 * xs[0] * (1 + y * y)) * ni * fmpq(1, 4) * E2 + 12 * y * (1 + y * y))
print("(6.1) holds identically:", idt == 0)
c6 = C32.coeff(-6)
print("[l^-6]C32 = -3(1+y^2)/n [l^-2]Q2:", C.red(c6 + 3 * (1 + y * y) * ni * E2) == 0)


# Elimination, independent of the lane's multipliers: find a variable occurring linearly in E3 with an invertible
# coefficient (a rational number times powers of n), solve, then the same for E2; substitute into [l^-5]C32.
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


def invertible(c):
    """c = rational * n^a * ni^b * ti^c * (1+y^2)^d ?  return its inverse or None"""
    for dd in range(4):
        cc = C.red(c * ti**dd)
        if len(cc) == 1:
            inv = invertible1(cc)
            if inv is not None:
                return C.red(inv * ti**dd)
    return None


def invertible1(c):
    if len(c) != 1:
        return None
    (mon, cf), = c.to_dict().items()
    md = dict(zip(names, mon))
    if any(md[v] for v in names if v not in ("n", "ni", "ti")):
        return None
    inv = C.ctx.constant(1 / cf) * ni ** md["n"] * n ** md["ni"]
    inv = inv * (1 + y * y) ** md["ti"]
    return C.red(inv)


def solve_linear(eq, prefer):
    for v in prefer:
        i = names.index(v)
        if eq.degrees()[i] != 1:
            continue
        cv = coeff_in(eq, v, 1)
        inv = invertible(cv)
        if inv is not None:
            return v, C.red(-(eq - cv * g[v]) * inv), cv
    return None, None, None


v3, val3, cv3 = solve_linear(E3, ["kap3", "x4", "pp", "b02", "b20"])
print("E3 = [l^-1]Q2 solved for", v3, "coefficient", cv3, flush=True)
if v3 is None:
    for v in ["kap3", "x4", "pp", "b02", "b20"]:
        print("  coefficient of", v, "in E3:", show(coeff_in(E3, v, 1)), "degree", E3.degrees()[names.index(v)])
    print("No unknown of E3 has a unit coefficient for all y (kap3: 10/3 ti - 2/3 = 2(4-y^2)/(3(1+y^2)) vanishes at"
          " y = +-2), so a naive elimination needs a case split; the identity (6.1) above, with polynomial"
          " multipliers, is the decisive check.")
    sys.exit(0)
E2s = subst(E2, v3, val3)
v2, val2, cv2 = solve_linear(E2s, ["pp", "b02", "b20", "I2"])
print("E2 = [l^-2]Q2 solved for", v2, "coefficient", cv2, flush=True)
if v2 is None:
    for v in ["pp", "b02", "b20", "kap2", "x3"]:
        print("  coefficient of", v, "in E2:", show(coeff_in(E2s, v, 1)))
    sys.exit(0)
val3 = subst(val3, v2, val2)


def elim(f):
    return subst(subst(f, v3, val3), v2, val2)


for j in range(C32.val, -4):
    print(f"[l^{j}] C32 after elimination:", show(elim(C32.coeff(j))), flush=True)
for j in range(Q3.val, -5):
    print(f"[l^{j}] Q3 after elimination:", show(elim(Q3.coeff(j))), flush=True)
print(f"done ({time.time()-t0:.1f} s)")
