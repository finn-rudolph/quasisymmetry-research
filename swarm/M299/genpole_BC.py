"""M299. x regular at a pole of K of order -m (regimes B and C of genpole_xreg_m.py; exact, python-flint + sympy).

B1 (m = -1, s = -1): K = l^-1 (kap0 + kap1 l + ...), x = x0 + x1 l + ..., Y = y/l + ... with y = sigma i/2
   (Q2's leading balance y = +- i m/2); Riccati gives y = kap0 (x1 - x0^2 - n^2)/(2n), so
   x1 = x0^2 + n^2 + 2 n y / kap0.  Symbolic elimination (sympy): Q2 solved for x2, x4, x5; C32, Q3 reduced.
C2k (C4, C6; m = -2k, s = -k): K = l^m (kap0 + ...), kap0 = -4 y^2 (Q2's leading balance); x regular with
   x' - x^2 - n^2 = O(l^k) (Riccati recursion for x_1..x_k) and the l^k coefficient of that bracket = -n/(2y), so that
   Y = K (bracket)/(2n) = y l^-k + ...
CMh (C3h, C5h; m = -M odd, s = -M/2): the same in Puiseux series in mu = l^(1/2) (d/dl mu^b = (b/2) mu^(b-2)).
Mode "fast" (C cases): exact elimination at random rational points.  Constants and x0 random; Q2's coefficients are
solved in turn for the Laurent coefficient of highest index that occurs linearly with a constant coefficient (when
none does, the lowest unknown in the coefficient is given a random value: free data); then the coefficients of C32
and Q3 are evaluated exactly.  The value of the first non-zero C32 coefficient is compared with the conjecture
-(3m(3m-2)/4) y^3 (printed as "conjectured").
usage: genpole_BC.py B1 [sigma=+1|-1] [PREC]        genpole_BC.py C4|C6|C3h|C5h 1 PREC fast NTRIALS
"""
import sys, time
sys.path.insert(0, "swarm/X162")
sys.path.insert(0, "swarm/M299")
from flint import fmpq_mpoly_ctx, fmpq
import genpole_ser as GS
import cartesian as C
import sympy as sp

CASE = sys.argv[1] if len(sys.argv) > 1 else "B1"
SIG = int(sys.argv[2]) if len(sys.argv) > 2 else 1
PREC = int(sys.argv[3]) if len(sys.argv) > 3 else 6
CONST2 = ["b20", "b11", "b02", "pp"]
CONST3 = ["c30", "c21", "c12", "c03", "I4", "j2"]
HALF = CASE.endswith("h")   # C3h, C5h: m = -M (M odd), s = -M/2: Puiseux series in mu = l^(1/2), exponents in mu
MH = int(CASE[1:-1]) if HALF else None
KC = int(CASE[1:]) // 2 if CASE[0] == "C" and not HALF else None   # C4: k = 2, C6: k = 3 (m = -2k, s = -k)
KN = [f"kap{j}" for j in range(1, PREC + 4 + (KC or 0) + (MH + 1 if HALF else 0))]
ARC = CASE in ("D2", "D2y0")   # control (D2y0: with y = 0, i.e. x1 = n^2/3): x = -1/l + 0 + x1 l + ..., K = l^-2 (kap0 + ...): the type of place of X151's arc
if CASE == "B1":
    XN = ["x0"] + [f"x{j}" for j in range(2, PREC + 2)]
    head = ["i", "kap0", "ki0"]
elif ARC:
    XN = [f"x{j}" for j in range(1, PREC + 3)]
    head = ["i", "kap0", "ki0"]
elif HALF:
    XN = ["x0"] + [f"x{j}" for j in range(MH + 3, PREC + MH + 5)]
    head = ["i", "y", "yi"]
else:
    XN = ["x0"] + [f"x{j}" for j in range(KC + 2, PREC + KC + 3)]
    head = ["i", "y", "yi"]
CN = head + ["n", "ni", "I2"] + CONST2 + CONST3 + KN + XN
cr = fmpq_mpoly_ctx.get(CN, "degrevlex")
g = dict(zip(CN, cr.gens()))
I, n, ni = g["i"], g["n"], g["ni"]
if CASE == "B1" or ARC:
    rel = [I * I + 1, g["kap0"] * g["ki0"] - 1, n * ni - 1]
else:
    rel = [I * I + 1, g["y"] * g["yi"] - 1, n * ni - 1]


def cred(f):
    for _ in range(60):
        prev = f
        for r in rel:
            f = f % r
        if f == prev:
            return f
    raise RuntimeError("cred did not settle")


Ser = GS.make(cr, cred)
c1 = cr.constant(1)
half = fmpq(1, 2)
x0 = g["x0"] if "x0" in g else cr.constant(0)
XV = -1 if ARC else 0      # valuation of x
if ARC:
    m_, kap0, ki0 = -2, g["kap0"], g["ki0"]
    xs = [cr.constant(-1), cr.constant(0)] + [g[f"x{j}"] for j in range(1, PREC + 3)]
    if CASE == "D2y0":
        xs[2] = cred(n * n * fmpq(1, 3))
    sval, yv = None, None
elif CASE == "B1":
    m_, kap0, ki0 = -1, g["kap0"], g["ki0"]
    yv = cred(I * SIG * half)
    x1 = cred(x0 * x0 + n * n + 2 * n * yv * ki0)
    xs = [x0, x1] + [g[f"x{j}"] for j in range(2, PREC + 2)]
    sval = -1
elif HALF:
    # d/dl mu^b = (b/2) mu^(b-2): replace the derivative of the series class (all series here are in mu)
    def _der_mu(self):
        return Ser(self.val - 2, [cred(c * fmpq(self.val + j, 2)) for j, c in enumerate(self.cf)])
    Ser.der = _der_mu
    m_ = -2 * MH                              # K = mu^(-2M) (kap0 + kap1 mu + ...), i.e. l^-M
    yv, yi = g["y"], g["yi"]
    kap0 = cred(-4 * yv * yv)
    ki0 = cred(-yi * yi * fmpq(1, 4))
    # bracket x' - x^2 - n^2 at mu^j: ((j+2)/2) x_{j+2} - sum_{a+b=j} x_a x_b - n^2 delta_j0; zero for j < 3 and
    # -n/(2y) at j = M (so that Y = y mu^-M + ...); x1 = 0 from j = -1
    xs = [x0, cr.constant(0)]
    for j in range(MH + 1):
        conv = sum((xs[a] * xs[j - a] for a in range(j + 1)), cr.constant(0))
        rhs = conv + (n * n if j == 0 else 0) + (-n * yi * half if j == MH else 0)
        xs.append(cred(rhs * fmpq(2, j + 2)))
    xs += [g[f"x{j}"] for j in range(MH + 3, PREC + MH + 5)]
    sval = -MH
else:
    # m = -2k, s = -k: x' - x^2 - n^2 = O(l^k) (Riccati recursion for x_1..x_k), then the l^k coefficient of the
    # bracket is -n/(2y), so that Y = K (bracket)/(2n) = y l^-k + ... with kap0 = -4 y^2.
    m_ = -2 * KC
    yv, yi = g["y"], g["yi"]
    kap0 = cred(-4 * yv * yv)
    ki0 = cred(-yi * yi * fmpq(1, 4))
    xs = [x0]
    for j in range(KC + 1):
        conv = sum((xs[a] * xs[j - a] for a in range(j + 1)), cr.constant(0))
        rhs = conv + (n * n if j == 0 else 0) + (-n * yi * half if j == KC else 0)
        xs.append(cred(rhs * fmpq(1, j + 1)))
    xs += [g[f"x{j}"] for j in range(KC + 2, PREC + KC + 3)]
    sval = -KC
assert cred(kap0 * ki0) == 1
K = Ser(m_, [kap0] + [g[s] for s in KN])
Kinv = K.inv(ki0)
x = Ser(XV, xs)
p = (x + (K.der() * Kinv).scale(cr.constant(half))).trim(-2 if HALF else -1, PREC + 1)
inner = x.der() - x * x - (Ser.const(c1, len(xs)) - Kinv * Kinv).scale(n * n)
Y = (K * inner).scale(ni * half)
first = next(j for j, c in enumerate(Y.cf) if c != 0)
Y = Y.trim(Y.val + first, PREC + 1)
if not ARC:
    assert Y.val == sval and cred(Y.cf[0] - yv) == 0, (Y.val, Y.cf[0])
x = x.trim(XV, PREC + 1)

sy = {s_: sp.Symbol(s_) for s_ in CN}
sy["i"] = sp.I
sy["ni"] = 1 / sy["n"]
if CASE == "B1" or ARC:
    sy["ki0"] = 1 / sy["kap0"]
else:
    sy["yi"] = 1 / sy["y"]


def tosym(f):
    e = 0
    for mon, cf in f.to_dict().items():
        t = sp.Rational(int(cf.p), int(cf.q))
        for nm_, ex in zip(CN, mon):
            if int(ex):
                t *= sy[nm_] ** int(ex)
        e += t
    return sp.together(sp.expand(e))


t0 = time.time()
vals = {"K": K.trim(m_, PREC + 1), "Ki": Kinv.trim(-m_, PREC + 1), "x": x, "nu": n, "ni": ni}
pj, tj = p, Y
for j in range(6):
    vals[f"P{j}"], vals[f"T{j}"] = pj, tj
    pj, tj = pj.der(), tj.der()
for nm in ["I2"] + CONST2 + CONST3:
    vals[nm] = g[nm]
R = C.raw(top=4, plateau=False)
print(f"case {CASE}, sigma {SIG}: K = l^{m_} ({sp.factor(tosym(kap0))} + ...), Y = ({sp.factor(tosym(Y.cf[0]))}) l^{Y.val}"
      f" + ..., p = ({sp.factor(tosym(p.coeff(p.val)))}) (series variable)^{p.val} + ..."
      + ("   [series variable mu = l^(1/2)]" if HALF else ""))
out = {}
for nm in ("Q2", "C32", "Q3"):
    ser = GS.eval_raw(cr, cred, Ser, R[nm], C.names, vals, PREC + 1)
    out[nm] = ser
    print(f"{nm}: series from l^{ser.val}, known to l^{ser.top()-1}  ({time.time()-t0:.1f} s)", flush=True)

if len(sys.argv) > 4 and sys.argv[4] == "fast" and CASE[0] in "CD":
    # exact elimination at random rational points (python-flint): the constants and x0 get random values; the
    # Laurent coefficients kap_j, x_j stay symbolic; each Q2 coefficient (lowest first) is solved for the unknown of
    # highest index that occurs linearly with a constant coefficient; the unknowns left over get random values at the
    # end; then the coefficients of C32 and Q3 are evaluated (exact rationals).
    import random
    UNK = [v for v in KN + XN if v != "x0"]
    if CASE == "D2y0":
        UNK = ["pp"] + UNK      # [l^-4]Q2 is linear in pp (as E2 for G): solve it for pp
    idx = lambda v: (10**6, True) if v == "pp" else (int(v[3:]) if v.startswith("kap") else int(v[1:]), v.startswith("x"))
    ntr = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    for trial in range(ntr):
        rnd = random.Random(7000 + trial)
        rv = lambda: fmpq(rnd.choice([-1, 1]) * rnd.randint(1, 40), rnd.randint(1, 9))
        val = {v: rv() for v in CN if v not in UNK and v not in ("i", "yi", "ni", "ki0")}
        val["ni"] = 1 / val["n"]
        if "y" in val:
            val["yi"] = 1 / val["y"]
        if "kap0" in val:
            val["ki0"] = 1 / val["kap0"]
        solved = {}

        def ev(c):
            # repeated until stable: the solved expressions may contain unknowns that got values later
            imgs = [cr.constant(val[v]) if v in val else solved[v] if v in solved else g[v] for v in CN]
            for _ in range(len(solved) + 2):
                c2 = c.compose(*imgs)
                if c2 == c:
                    return c2
                c = c2
            return c

        log = []
        base_done = False
        for j in range(len(out["Q2"].cf)):
            pw = out["Q2"].val + j
            e = ev(out["Q2"].cf[j])
            if e == 0:
                continue
            dg = dict(zip(CN, e.degrees()))
            if not base_done:
                # first non-trivial coefficient: solve it for its highest unknown, the other unknowns in it are the
                # base free data (random values)
                occ = [u for u in UNK if int(dg[u])]
                top_ = max(occ, key=idx)
                for u in occ:
                    if u != top_:
                        val[u] = rv()
                log.append(f"base free data {[u for u in occ if u != top_]}")
                base_done = True
                e = ev(out["Q2"].cf[j])
                dg = dict(zip(CN, e.degrees()))
            cands = [u for u in UNK if u not in solved and u not in val and int(dg[u]) == 1
                     and e.derivative(u).is_constant()]
            while not cands:
                # stuck: give the lowest unknown in this coefficient a random value (it is then free data), retry
                occ = [u for u in UNK if int(dg[u]) and u not in val and u not in solved]
                if len(occ) < 2:
                    break
                low = min(occ, key=idx)
                val[low] = rv()
                log.append(f"{low} made free")
                e = ev(out["Q2"].cf[j])
                dg = dict(zip(CN, e.degrees()))
                cands = [u for u in UNK if u not in solved and u not in val and int(dg[u]) == 1
                         and e.derivative(u).is_constant()]
            if not cands:
                occ = {u: int(dg[u]) for u in UNK if int(dg[u]) and u not in val}
                for u in occ:
                    d_ = e.derivative(u)
                    log.append(f"(d/d{u}: {len(d_)} terms, variables "
                               f"{[v for v, dd in zip(CN, d_.degrees()) if int(dd)]})")
                log.append(f"[l^{pw}]Q2: no unknown occurs linearly with a constant coefficient (unknowns and degrees "
                           f"{occ}; terms {len(e)}); left as a constraint")
                continue
            var = max(cands, key=idx)
            a = e.derivative(var)
            sol = (e - a * g[var]) * fmpq(-1) / a.leading_coefficient()
            for u in list(solved):
                solved[u] = solved[u].compose(*[sol if v == var else g[v] for v in CN])
            solved[var] = sol
            log.append(f"{var} from [l^{pw}]Q2")
        free = [u for u in UNK if u not in solved and u not in val]
        for u in free:
            val[u] = rv()
        # evaluate the solved unknowns completely (their expressions may contain the free data just fixed)
        for _ in range(len(solved) + 1):
            for u in list(solved):
                solved[u] = solved[u].compose(*[cr.constant(val[v]) if v in val else
                                                solved[v] if (v in solved and v != u) else g[v] for v in CN])
        assert all(s_.is_constant() for s_ in solved.values())
        used_free = sorted({u for nm in out for c in out[nm].cf for u in free
                            if int(dict(zip(CN, c.degrees()))[u])}, key=idx)
        mlam = m_ // 2 if HALF else m_
        pred = fmpq(-3 * mlam * (3 * mlam - 2), 4) * val["y"] ** 3 if "y" in val else None
        if ARC:
            if CASE == "D2y0":
                yA = 2 * val["kap0"] * val["x2"] / val["n"] if "x2" in val else "x2 solved"
            else:
                yA = val["kap0"] * (3 * val["x1"] - val["n"] ** 2) / (2 * val["n"]) if "x1" in val else "x1 solved"
            head_ = (f"trial {trial}: arc type, kap0 = {val['kap0']}, n = {val['n']}, x1 = {val.get('x1')}, "
                     f"{'y1 = residue of Y = 2 kap0 x2/n' if CASE == 'D2y0' else 'y = kap0 (3 x1 - n^2)/(2n)'} = {yA}; ")
        else:
            head_ = (f"trial {trial}: m = {mlam} (exponents printed in {'mu = l^(1/2)' if HALF else 'l'}), "
                     f"y = {val['y']}, n = {val['n']}, x0 = {val['x0']}; "
                     f"conjectured first C32 obstruction -(3m(3m-2)/4) y^3 = {pred}; ")
        print(head_ + "; ".join(log)
              + f"; free (random) Laurent coefficients that occur: {used_free}")
        for nm in ("Q2", "C32", "Q3"):
            ser = out[nm]
            row = []
            for j in range(len(ser.cf)):
                c = ev(ser.cf[j])
                assert c.is_constant()
                row.append(f"l^{ser.val + j}: {c.leading_coefficient() if c != 0 else 0}")
            print(f"   {nm}: " + ";  ".join(row))
    sys.exit(0)

for nm, ser in out.items():
    for j in range(len(ser.cf)):
        c = ser.cf[j]
        if c == 0:
            print(f"  {nm}[l^{ser.val + j}] = 0")
            continue
        dg = dict(zip(CN, c.degrees()))
        used = sorted(v for v, d in dg.items() if int(d) and v not in ("i", "ni", "ki0", "yi"))
        txt = str(sp.factor(tosym(c), extension=sp.I)) if len(c) <= 14 else "(not factored)"
        print(f"  {nm}[l^{ser.val + j}]: {len(c)} terms; variables {used}\n      = {txt[:700]}")

# ---- elimination: solve the Q2 coefficients in turn for one Laurent coefficient each, then reduce C32 and Q3 ----
SOLVE = {"B1": [(-3, ["x2"]), (-1, ["x4"]), (0, ["x5"])], "D2": [], "D2y0": [],
         "C4": [(-4, ["x5", "pp"]), (-3, ["x6", "kap3"]), (-2, ["kap3", "x4", "kap2"]), (-1, ["x7", "kap4"]),
                (0, ["x8", "kap5"])]}[CASE]
GENERIC = CASE == "C4"     # allow solving with a coefficient that depends on pole data (generic branch; printed)
subs = {}
for pw, cands in SOLVE:
    if pw >= out["Q2"].top():
        break
    e = sp.expand(sp.numer(sp.together(tosym(out["Q2"].coeff(pw)).subs(subs))))
    if e == 0:
        print(f"  [l^{pw}]Q2 vanishes after the substitutions; nothing solved")
        continue
    allowed = {sy[k_] for k_ in ("n", "y", "kap0") if k_ in sy}      # non-zero by assumption
    lin = [c_ for c_ in cands if sp.degree(e, sy[c_]) == 1 and sp.diff(e, sy[c_]).free_symbols <= allowed]
    if not lin and GENERIC:
        lin = [c_ for c_ in cands if sp.degree(e, sy[c_]) == 1]
    if not lin:
        print(f"  [l^{pw}]Q2: none of {cands} occurs linearly with a pole-data-free coefficient; degrees "
              f"{[sp.degree(e, sy[c_]) for c_ in cands]}; stop")
        break
    var = lin[0]
    v = sy[var]
    sol = sp.solve(e, v)[0]
    print(f"  solve [l^{pw}]Q2 for {var}: coefficient {sp.factor(sp.diff(e, v))}")
    subs = {k_: sp.together(val.subs(v, sol)) for k_, val in subs.items()}
    subs[v] = sol
for nm in ("Q2", "C32", "Q3"):
    ser = out[nm]
    for j in range(len(ser.cf)):
        pw = ser.val + j
        c = ser.cf[j]
        if c == 0:
            continue
        r = sp.factor(sp.together(tosym(c).subs(subs)))
        txt = str(r) if len(str(r)) < 700 else f"({len(sp.Add.make_args(sp.expand(sp.numer(r))))} terms in the numerator)"
        print(f"  after elimination {nm}[l^{pw}] = {txt}")
