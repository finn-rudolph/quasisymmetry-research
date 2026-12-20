"""Referee of M293: an independent local engine at a ratio -1 divergent-spin place with shear and both cubic pairs.

Independent of M293, X151 and X158 code from the equations on:
  * rows: X162's Cartesian disk (b29712d1, its own derivation), j2 and c03 free, the transported cubic kernel added
    to beta_3 (as in pairs_x162.py); reduced rows Q,C,M,N,A,B by X151's published multipliers (X162's reduced());
  * the pairs enter as X162's oscillators a3,b3 (index one) and c3,d3 (index three) themselves, written through the
    D-eigenfunctions phi_m = z^m exp(m Int w dz/z), D phi_m = m S n phi_m; no use of X158 (1)-(2) or M293's targets;
  * own truncated Laurent series and own elimination.
Chart (X151 spin.md): z = t/(n k), x = S n X, p = S n V, T = g U/(n z), D = -S n (V - X) z d/dz, S^2 = -1,
X_0 = U_0 = 1, V_0 = 0 (r = -1).  Rows are normalised by z^w, w = 2,3,2,4,6,6 for Q,C,M,N,A,B (checked: no monomial
has a lower valuation).  Real g: b11 = 0 and c03 = c21 are imposed after the order-0 equations show the forms
Delta = -1/2 - 3g + S b11 and c30 = S(c03 - c21) + real (printed).
usage: ind_o1.py <g>   (complex profiles: b11, c03 kept; prints the order-one solution and stops)
"""
import sys, time
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0, "swarm/X162")
import cartesian as X
from qslib import singular

T0 = time.time()
G = fmpq(*map(int, sys.argv[1].split('/'))) if '/' in sys.argv[1] else fmpq(int(sys.argv[1]))
L = 2
CH = int(sys.argv[3]) if len(sys.argv) > 3 else 0
TO = int(sys.argv[4]) if len(sys.argv) > 4 else 900

# ---------------------------------------------------------------- rows with shear and the cubic pair (X162)
orig = X.data


def data(top, plateau):
    S_, beta, I, Gd, om = orig(top, False)
    g, u, v, q = X.g, X.u, X.v, X.q
    ker3 = q*(g['a3']*u + g['b3']*v) + g['c3']*(u**3 - 3*u*v*v) + g['d3']*(3*u*u*v - v**3)
    assert X.red(X.D(ker3) + X.n*X.R(ker3)) == 0
    beta = dict(beta)
    beta[3] = beta[3] + ker3
    return S_, beta, I, Gd, om


X.data = data
ROWS = X.reduced(X.raw(4, plateau=False), width=6)
WT = dict(Q=2, C=3, M=2, N=4, A=6, B=6)

# ---------------------------------------------------------------- my ring
SER = [f"{c}{j}" for c in "XVU" for j in range(1, L + 1)]
PROF = "b20 b02 b11 c30 c21 c12 c03 e40 e31 e22 e13 e04 I2 I4 pp pp2 j2".split()
AMP = "cp1 cm1 cp3 cm3".split()
FREE = ["fA", "fR", "fD", "fE", "fF", "fG"]
NAMES = ["S", "nu", "ni"] + SER + PROF + AMP + FREE
R = fmpq_mpoly_ctx.get(NAMES)
gen = dict(zip(NAMES, R.gens()))
IDX = {s: i for i, s in enumerate(NAMES)}
ZERO, ONE = R.constant(0), R.constant(1)
S, nu, ni = gen["S"], gen["nu"], gen["ni"]
BASE = {"S", "nu", "ni"}


def red(f):
    return (f % (S*S + 1)) % (nu*ni - 1)


def used(f):
    return [NAMES[j] for j, e in enumerate(f.degrees()) if e > 0]


def subst(f, sub):
    """sub: name -> polynomial."""
    if not any(f.degrees()[IDX[k]] > 0 for k in sub):
        return f
    return red(f.compose(*[sub.get(nm, gen[nm]) for nm in NAMES]))


def unit_inverse(c):
    """inverse of c = nu^k (alpha + beta S), or None."""
    c = red(c)
    if not c or not set(used(c)) <= BASE:
        return None
    d = c.to_dict()
    ks = {int(m[IDX["nu"]]) - int(m[IDX["ni"]]) for m in d}
    if len(ks) != 1:
        return None
    k = ks.pop()
    al = sum((cf for m, cf in d.items() if m[IDX["S"]] == 0), fmpq(0))
    be = sum((cf for m, cf in d.items() if m[IDX["S"]] == 1), fmpq(0))
    nn = al*al + be*be
    if nn == 0:
        return None
    inv = (al - be*S)*(1/nn)
    inv = inv*(ni**k if k >= 0 else nu**(-k))
    inv = red(inv)
    assert red(inv*c) == ONE
    return inv


# ---------------------------------------------------------------- row tables: jet key -> profile polynomial
JET = ['x'] + [f"P{i}" for i in range(13)] + [f"T{i}" for i in range(13)] + ['a3', 'b3', 'c3', 'd3']
VAL = dict(x=0, a3=-1, b3=-1, c3=-3, d3=-3, **{f"P{i}": 0 for i in range(13)}, **{f"T{i}": -1 for i in range(13)})
MAP = {}            # X162 name -> my polynomial (profiles)
for nm in X.names:
    if nm in PROF or nm in ("nu", "ni"):
        MAP[nm] = gen[nm]
TABLE = {}
for s, f in ROWS.items():
    tab = {}
    for mon, cf in f.to_dict().items():
        e = dict(zip(X.names, [int(t) for t in mon]))
        w = e.get('k', 0) - e.get('ki', 0)
        assert w % 2 == 0
        key = tuple((j, e[j]) for j in JET if e.get(j, 0))
        val = -w + sum(VAL[j]*p for j, p in key)
        assert val >= -WT[s], (s, key, w)
        prof = R.constant(cf)
        for nm, p in e.items():
            if not p or nm in JET or nm in ('k', 'ki'):
                continue
            assert nm in MAP, nm
            prof = prof*MAP[nm]**p
        prof = prof*((G*ni*ni)**(w//2) if w >= 0 else (nu*nu/G)**(-w//2))
        tab[(w, key)] = tab.get((w, key), ZERO) + prof
    TABLE[s] = {k: red(v) for k, v in tab.items() if red(v)}
print("rows:", {s: len(f) for s, f in ROWS.items()}, "| jet keys:", {s: len(t) for s, t in TABLE.items()}, flush=True)


# ---------------------------------------------------------------- truncated Laurent series (val, [c_0..c_L])
def mul(a, b):
    (va, ca), (vb, cb) = a, b
    out = [ZERO]*(L + 1)
    for i, x in enumerate(ca):
        if not x:
            continue
        for j in range(L + 1 - i):
            if cb[j]:
                out[i + j] += x*cb[j]
    return (va + vb, [red(c) for c in out])


def scal(c, a):
    return (a[0], [red(c*x) for x in a[1]])


def add(a, b):
    assert a[0] == b[0]
    return (a[0], [red(x + y) for x, y in zip(a[1], b[1])])


def zd(a):
    v, c = a
    return (v, [red((v + j)*x) for j, x in enumerate(c)])


def shift(a, m):
    """multiply by z^m, keep the valuation label of the result at a[0] (m >= 0): coefficient list shifts."""
    v, c = a
    return (v, [ZERO]*m + c[:L + 1 - m])


class State:
    def __init__(self):
        self.val = {}         # series coefficient name -> current expression

    def series(self, i):
        """X, V, U with coefficients through order i (higher ones zero)."""
        def ser(c, c0):
            return (0, [c0] + [self.val.get(f"{c}{j}", gen[f"{c}{j}"]) if j <= i else ZERO for j in range(1, L + 1)])
        return ser("X", ONE), ser("V", ZERO), ser("U", ONE)


def build(st, i):
    Xs, Vs, Us = st.series(i)
    VmX = add(Vs, scal(-ONE, Xs))
    Dm = scal(-S*nu, VmX)

    def D(a):
        return mul(Dm, zd(a))
    jets = {'x': scal(S*nu, Xs)}
    p = scal(S*nu, Vs)
    T = (-1, [red(G*ni*c) for c in Us[1]])
    for k in range(10):
        jets[f"P{k}"], jets[f"T{k}"] = p, T
        p, T = D(p), D(T)
    # oscillators through phi_m = z^m exp(m Int w dz/z)
    delta = add(VmX, (0, [ONE] + [ZERO]*L))
    dl = delta[1]
    assert not dl[0]
    w = [ZERO]*(L + 1)
    for j in range(1, L + 1):
        w[j] = red(dl[j] + sum((dl[m]*w[j - m] for m in range(1, j)), ZERO))

    def E(m):
        F = [ONE] + [ZERO]*L
        for j in range(1, L + 1):
            F[j] = red(sum((w[l]*F[j - l] for l in range(1, j + 1)), ZERO)*fmpq(m, j))
        return F

    def osc(cp, cm, m, imag):
        Ep, Em = E(m), E(-m)
        out = []
        for j in range(L + 1):
            pole = Em[j]
            zer = Ep[j - 2*m] if j - 2*m >= 0 else ZERO
            out.append(red((cp*zer - cm*pole)*(-S)/2) if imag else red((cp*zer + cm*pole)/2))
        return (-m, out)
    jets['a3'] = osc(gen['cp1'], gen['cm1'], 1, False)
    jets['b3'] = osc(gen['cp1'], gen['cm1'], 1, True)
    jets['c3'] = osc(gen['cp3'], gen['cm3'], 3, False)
    jets['d3'] = osc(gen['cp3'], gen['cm3'], 3, True)
    cache = {}

    def prod(key):
        if key in cache:
            return cache[key]
        if not key:
            r = (0, [ONE] + [ZERO]*L)
        else:
            (j, pw) = key[-1]
            rest = key[:-1] + (((j, pw - 1),) if pw > 1 else ())
            r = mul(prod(rest), jets[j])
        cache[key] = r
        return r
    out = {}
    for s, tab in TABLE.items():
        acc = ZERO
        for (w2, key), prof in tab.items():
            v, c = prod(key)
            v -= w2
            j = i - WT[s] - v
            if 0 <= j <= L and c[j]:
                acc += prof*c[j]
        out[s] = red(acc)
    # Riccati: D x - x^2 - n^2 + n^6 z^4/g^2 - 2 n^3 z U / ... (X162 rates of x), normalised by 1/n^2
    xx = jets['x']
    ric = add(D(xx), scal(-ONE, mul(xx, xx)))
    # x' = x^2 + n^2 (1 - ki^4) + 2 n T ki^2 with ki^2 = n^2 z^2/g, T = g U/(n z): 2 n T ki^2 = 2 n^2 z U
    c = ric[1][i] - (nu*nu if i == 0 else ZERO) + (nu**6/(G*G) if i == 4 else ZERO) \
        - (2*nu*(G*ni*Us[1][i - 1])*(nu*nu/G) if i >= 1 else ZERO)
    out['Ric'] = red(c)
    return out


st = State()
pool = []           # (label, polynomial)
freed = []
sol = []


def apply(sub):
    global pool
    pool = [(k, subst(f, sub)) for k, f in pool]
    pool = [(k, f) for k, f in pool if f]
    for k in list(st.val):
        st.val[k] = subst(st.val[k], sub)
    for k in sub:
        if k in SER:
            st.val[k] = sub[k]
    for t in range(len(sol)):
        sol[t] = (sol[t][0], subst(sol[t][1], sub))


def pivot(f, v):
    if f.degrees()[IDX[v]] != 1:
        return None
    cf = red(f.derivative(IDX[v]))
    if cf.degrees()[IDX[v]]:
        return None
    inv = unit_inverse(cf)
    if inv is None:
        return None
    return red(-(f - gen[v]*cf)*inv)


def eliminate(cands, labels=None):
    prog = True
    while prog:
        prog = False
        for v in cands:
            for k, f in sorted(pool, key=lambda kv: len(kv[1])):
                if labels is not None and k not in labels:
                    continue
                val = pivot(f, v)
                if val is None:
                    continue
                sol.append((v, val))
                apply({v: val})
                print("   solve", v, "from", k, "(%d terms)" % len(val), flush=True)
                prog = True
                break
            if prog:
                break


ORDER0 = ['c30', 'b02']
ORDER1 = ['X1', 'pp', 'j2', 'b20', 'cm3']
LATE = ['c12', 'I4', 'c21', 'e40', 'e31', 'cm1', 'e22', 'e04', 'pp2', 'cp1', 'e13', 'cp3']
for i in range(0, L + 1):
    y = build(st, i)
    # substitute every value solved so far (profiles, amplitudes, reality) into the new equations
    known = dict(sol)

    y = {k: subst(subst(f, {kk: vv for kk, vv in known.items() if kk in ('b11', 'c03')}), known) for k, f in y.items()}
    labs = []
    for k, f in y.items():
        if f:
            pool.append((f"{k}{i}", f))
            labs.append(f"{k}{i}")
    print("order", i, ": nonzero", {k: len(f) for k, f in y.items() if f}, "| %.0f s" % (time.time() - T0), flush=True)
    if i == 0:
        eliminate(ORDER0, labs)
        for v, val in sol:
            print("  ", v, "=", val, flush=True)
        # reality for real g: b11 = 0 (Delta real), c03 = c21 (c30 real)
        assert not pool, pool
    elif i == 1:
        eliminate(['X1'], labs)
        eliminate(['pp', 'j2', 'b20', 'cm3'], labs)
        import sympy as sp
        P, Sb, W, g_ = sp.symbols('P S W g')
        def tosy(f):
            out = 0
            for m, c in f.to_dict().items():
                t = sp.Rational(int(c.p), int(c.q))
                for nm, e in zip(NAMES, m):
                    if int(e):
                        t *= {'S': sp.I, 'nu': sp.Symbol('n'), 'ni': 1/sp.Symbol('n'), 'V1': P, 'U1': P}.get(nm, sp.Symbol(nm))**int(e)
                out += t
            return sp.expand(out)
        sv = {v: tosy(val) for v, val in sol}
        gq = sp.Rational(int(G.p), int(G.q))
        n_, b11, I2 = sp.symbols('n b11 I2')
        Wv = I2*n_
        b02 = sv['b02'].subs(sv)
        d = sp.expand(2 - 4*sv['b20'] + 2*b02 - sv['pp']).subs(sv)
        H = sp.expand(sv['j2']/n_)
        print('order-one values (U1 = V1 = P, S = i), g =', gq)
        print('  Delta =', sp.expand(b02 - sv['b20']), '| X151:', sp.expand(-sp.Rational(1, 2) - 3*gq + sp.I*b11))
        print('  d     =', sp.expand(d))
        print('  X151 d=', sp.expand((gq + sp.Rational(1, 2))*P + 3*sp.I*b11 - (19*gq + 1)/2))
        print('  4H    =', sp.expand(4*H), '| X151:', sp.expand((2*gq + 1)*(2*P*gq - P - gq + 1)))
        print('  72b20 =', sp.expand(72*sv['b20']))
        print('  X151  =', sp.expand(-36*sp.I*b11 - 162*P*gq**2 - 111*P*gq - 3*P - 72*Wv*gq - 72*Wv + 59*gq**2 + 70*gq + 35))
        raise SystemExit(0)
    else:
        eliminate([f"X{i}", f"V{i}", f"U{i}"], labs)
        eliminate([f"{c}{j}" for j in range(1, i) for c in "XVU"])
    # series coefficients of this order left free
    for c in "XVU":
        nm = f"{c}{i}" if i else None
        if nm and nm not in st.val:
            # is it pinned later? keep the generator itself (a free unknown) for now
            pass
    print("   pool:", [(k, len(f)) for k, f in pool], flush=True)

eliminate(LATE + [f"{c}{j}" for j in range(1, L + 1) for c in "XVU"])
print("after elimination:", [(k, len(f), used(f)) for k, f in pool], "| %.0f s" % (time.time() - T0), flush=True)
jv = dict(sol).get('j2')
print("j2 =", jv if jv is not None and len(jv) < 30 else len(jv) if jv is not None else None, flush=True)

# ---------------------------------------------------------------- Groebner basis with the guard j2 != 0
vs = ["S", "nu", "ni"]
for _, f in pool + [("j2", jv)]:
    for v in used(f):
        if v not in vs:
            vs.append(v)
ix = [IDX[v] for v in vs]


def tod(f):
    out = {}
    for m, c in f.to_dict().items():
        assert all(int(e) == 0 for j, e in enumerate(m) if j not in ix)
        out[tuple(int(m[j]) for j in ix)] = c
    return out


sv = ["v" + v for v in vs] + ["zh"]
polys = [singular.poly(tod(f), sv[:-1], CH or None) for _, f in pool]
polys += [singular.poly(tod(S*S + 1), sv[:-1], CH or None), singular.poly(tod(nu*ni - 1), sv[:-1], CH or None),
          "(" + singular.poly(tod(jv), sv[:-1], CH or None) + ")*zh-1"]
script = singular.ring(CH, sv, "dp") + "\nideal I = " + ",\n".join(polys) + ";\noption(redSB);\nideal G = std(I);\n"
script += singular.emit("dim", "dim(G)") + singular.emit("G", "G")
run = singular.run(script, timeout=TO, max_rss_gb=2.5)
if not run.ok:
    print("Singular NOT OK:", run.summary(), flush=True)
    print("RESULT g=%s L=%d char=%d: NO ANSWER" % (G, L, CH))
    raise SystemExit(3)
Gb = run.values["G"]
print("variables", sv, "| equations", [k for k, _ in pool], "| dim", run.values["dim"])
print("RESULT g=%s L=%d char=%d:" % (G, L, CH), "UNIT" if Gb.strip() == "1" else "NOT UNIT " + Gb[:2000],
      "| %.0f s" % (time.time() - T0), flush=True)
