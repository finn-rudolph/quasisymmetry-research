"""M299 referee. The m = -1 exclusion of proof.md §6.2: K = l^-1 (kap0 + kap1 l + ...), x regular, Y = y/l + ...,
y = eps i/2.  Q2 is solved coefficient by coefficient (for the unknown of highest index that occurs linearly with an
invertible coefficient), then the C32 coefficients are printed.  X87's general rows, own Laurent engine.
usage: b1_check.py EPS"""
import sys, pickle, time
sys.path.insert(0, "swarm/M299/review")
from flint import fmpq
from laurent import Coef, Ser

EPS = int(sys.argv[1])
NK, NX = 9, 10
CONSTS = "b20 b11 b02 pp c30 c21 c12 c03 j2 I2 I4".split()
UNK = [f"kap{j}" for j in range(1, NK)] + ["x0"] + [f"x{j}" for j in range(2, NX)]
names = ["i", "kap0i", "ni", "kap0", "n"] + UNK + CONSTS
C = Coef(names, lambda g: [g["i"] ** 2 + 1, g["kap0"] * g["kap0i"] - 1, g["n"] * g["ni"] - 1])
g = C.g
I, n, ni, k0i = g["i"], g["n"], g["ni"], g["kap0i"]
y = C.red(EPS * I * fmpq(1, 2))
kc = [g["kap0"]] + [g[f"kap{j}"] for j in range(1, NK)]
xc = [g["x0"], C.red(g["x0"] ** 2 + n * n + 2 * n * y * k0i)] + [g[f"x{j}"] for j in range(2, NX)]
Kb = Ser(C, 0, kc, NK)
K = Kb.shift(-1)
h = Kb.inv(k0i).shift(1)
x = Ser(C, 0, xc, NX)
one = Ser.const(C, C.one, 10**9)
Y = (K * (x.D() - x * x - (one - h * h).scale(n * n))).scale(ni * fmpq(1, 2))
print("Y from l^%d: [l^-1]Y =" % Y.val, Y.coeff(-1))
xj, hj = [x], [h]
for j in range(7):
    xj.append(xj[-1].D()); hj.append(hj[-1].D())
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
        coef = C.ctx.constant(fmpq(int(cf.p), int(cf.q)))
        ser = Kp(kp // 2)
        for v, e in md.items():
            if v[0] in "Xh" and v[1:].isdigit():
                key = (v, e)
                if key not in cache:
                    cache[key] = (xj[int(v[1:])] if v[0] == "X" else hj[int(v[1:])]) ** e
                ser = ser * cache[key]
            elif v == "nu": coef = coef * n**e
            elif v == "ni": coef = coef * ni**e
            else: coef = coef * g[v] ** e
        term = ser.scale(C.red(coef))
        total = term if total is None else total + term
    return total
t0 = time.time()
Q2, C32 = expand("Q2"), expand("C32")
print(f"Q2 from l^{Q2.val} (< l^{Q2.prec}), C32 from l^{C32.val} (< l^{C32.prec})  ({time.time()-t0:.1f} s)", flush=True)
sh = lambda f: str(f) if len(str(f)) < 250 else f"<{len(f)} terms>"

def coeff_in(f, var, deg):
    i = names.index(var); out = {}
    for mon, cf in f.to_dict().items():
        if mon[i] == deg:
            mm = list(mon); mm[i] = 0; out[tuple(mm)] = cf
    return C.ctx.from_dict(out)

def subst(f, var, val):
    i = names.index(var); acc = C.zero
    for mon, cf in f.to_dict().items():
        mm = list(mon); e = mm[i]; mm[i] = 0
        acc += C.ctx.from_dict({tuple(mm): cf}) * val**e
    return C.red(acc)

def inverse(c):
    """inverse of c = q * i^a * kap0^b * kap0i^c * n^d * ni^e (a single monomial), else None"""
    c = C.red(c)
    if len(c) != 1:
        return None
    (mon, cf), = c.to_dict().items()
    md = dict(zip(names, mon))
    if any(md[v] for v in names if v not in ("i", "kap0", "kap0i", "n", "ni")):
        return None
    inv = C.ctx.constant(1 / cf) * (-I) ** md["i"] * k0i ** md["kap0"] * g["kap0"] ** md["kap0i"] * ni ** md["n"] * n ** md["ni"]
    inv = C.red(inv)
    assert C.red(inv * c - 1) == 0
    return inv

solved = {}
def apply(f):
    for v, val in solved.items():
        f = subst(f, v, val)
    return f
for j in range(Q2.val, Q2.prec):
    c = apply(Q2.coeff(j))
    if c == 0:
        print(f"[l^{j}] Q2 = 0"); continue
    done = False
    for v in reversed(UNK):
        if c.degrees()[names.index(v)] == 1:
            cv = coeff_in(c, v, 1)
            inv = inverse(cv)
            if inv is not None:
                val = C.red(-(c - cv * g[v]) * inv)
                for w_ in list(solved):
                    solved[w_] = subst(solved[w_], v, val)
                solved[v] = val
                print(f"[l^{j}] Q2 solved for {v} (coefficient {cv})", flush=True)
                done = True
                break
    if not done:
        print(f"[l^{j}] Q2 = {sh(c)}  (not solvable linearly; stop)")
        break
for j in range(C32.val, C32.prec):
    c = apply(C32.coeff(j))
    print(f"[l^{j}] C32 = {sh(c)}", flush=True)
    if c != 0:
        print("  uses:", [v for v in names if c.degrees()[names.index(v)] > 0])
        break
