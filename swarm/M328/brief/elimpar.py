"""M328 brief: elimp.py (M297 referee's copy) on real and imaginary parts; KEEP=right keeps Re M_m, Im N_m only.
M297. Guarded elimination over F_p[T,n,h] (no coefficient swell): exceptional g of the two-end system.

usage: elimp.py which N rows sign [p]
  which: '21' (no pairs), '25f' (first pair only), '25n' (no first pair, other pairs), '25a' (all pairs)
  sign '+': conjugate end T'=T (g>0);  '-': T'=-T (g<0).
Prints the guard factors (pivots assumed nonzero) and the residual; then Singular eliminates the residual to T."""
import sys, os, time, pickle
sys.path.insert(0, "swarm/M297/review/code")
sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx, fmpq
from qslib import singular
from fractions import Fraction

which, N, ROWS, sign = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
P = int(sys.argv[5]) if len(sys.argv) > 5 else 65537
JV = next(x for x in range(2, P) if x * x % P == P - 1)
AM = {"21": [], "25f": ["lam", "O"], "25n": ["be", "ga", "al", "alo", "F3", "F3o"],
      "25a": ["lam", "O", "be", "ga", "al", "alo", "F3", "F3o"]}[which]
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"] + AM
vars_ = ["j", "T", "n", "h"] + PROF + unk
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
j, n = G["j"], G["n"]
z = R.constant(0)
pairs = {}
if "lam" in AM:
    pairs.update({"a": (1, [j * n * G["lam"], z, j * n * G["O"]]), "b": (1, [-n * G["lam"], z, n * G["O"]])})
if "be" in AM:
    be, ga, al, alo, F3, F3o = [G[v] for v in ["be", "ga", "al", "alo", "F3", "F3o"]]
    pairs.update({"c": (2, [j * be, z, z, z, j * ga]), "d": (2, [-be, z, z, z, ga]),
                  "a3": (1, [j * al, z, j * alo]), "b3": (1, [-al, z, alo]),
                  "c3": (3, [j * F3, z, z, z, z, z, j * F3o]), "d3": (3, [-F3, z, z, z, z, z, F3o])})
t0 = time.time()
S, eqs = expand(R, G, N, rows=ROWS, pairs=pairs, verbose=False)
print("expanded %.1fs" % (time.time() - t0), flush=True)
# F_p ring: T n h + profiles + jets of both ends
pv = ["T", "n", "h"] + PROF + unk + [u + "c" for u in unk]
Rp = nmod_mpoly_ctx.get(pv, modulus=P)
Gp = dict(zip(pv, Rp.gens()))
names = list(R.names())


def to_p(f, copy):
    d = {}
    for mono, c in f.to_dict().items():
        e = dict(zip(names, map(int, mono)))
        co = int(c.p) * pow(int(c.q), -1, P) % P
        co = co * pow(JV if copy == 0 else P - JV, e["j"], P) % P
        if copy == 1 and sign == "-":
            co = co * pow(P - 1, e["T"], P) % P
        key = [0] * len(pv)
        for nm, k in e.items():
            if k and nm != "j":
                key[pv.index(nm + ("c" if copy == 1 and nm in unk else ""))] += k
        key = tuple(key)
        d[key] = (d.get(key, 0) + co) % P
    return Rp.from_dict({k: v for k, v in d.items() if v})


nh = Gp["n"] * Gp["h"] - 1
def red(f):
    return f % nh
order = []
inv2, invj = pow(2, -1, P), pow(JV, -1, P)
KEEP = os.environ.get("KEEP", "right")   # right: Re M_m, Im N_m (T real); all: both parts
def put(s, m):
    if m < len(eqs[s]) and eqs[s][m]:
        f0, f1 = red(to_p(eqs[s][m], 0)), red(to_p(eqs[s][m], 1))
        re_, im_ = red((f0 + f1) * inv2), red((f0 - f1) * inv2 * invj)
        if s in "RQC" or KEEP == "all":
            order.append((f"{s}{m}r", re_)); order.append((f"{s}{m}i", im_))
        elif s == "M":
            order.append((f"{s}{m}r", re_))
        elif s == "N":
            order.append((f"{s}{m}i", im_))
put("R", 1)
for m in range(N + 1):
    put("R", m + 1)
    for s in ROWS:
        put(s, m)
base = {"T", "n", "h"}
bidx = [pv.index(b) for b in base]
PP = ["b02", "c30", "c21", "c12", "I4", "e22", "e04", "e31", "e13", "pp2", "e40", "pp", "b20", "I2", "b11"]
AMP = [a + c for a in ["O", "lam", "F3", "be", "al", "alo", "ga", "F3o"] if a in AM for c in ("", "c")]
JETS = [f"{s}{i}{c}" for i in range(N, 0, -1) for s in "XVU" for c in ("", "c")]
guards = []


def only_base(c):
    return all(d == 0 for i, d in enumerate(c.degrees()) if i not in bidx)


def unitlike(c):
    return all(d == 0 or pv[i] in ("n", "h") for i, d in enumerate(c.degrees())) and len(c) == 1


def addguard(c):
    for fac, _ in c.factor()[1]:
        if not all(d == 0 or pv[i] in ("n", "h") for i, d in enumerate(fac.degrees())):
            fac = fac.subs({"n": 1, "h": 1}) if False else fac
            if all(fac != g for g in guards):
                guards.append(fac)


def content(q):
    groups = {}
    for mono, co in q.to_dict().items():
        key = tuple(d if i not in bidx else 0 for i, d in enumerate(mono))
        m = tuple(d if i in bidx else 0 for i, d in enumerate(mono))
        groups.setdefault(key, {})[m] = co
    g = None
    for dct in groups.values():
        f = Rp.from_dict(dct)
        g = f if g is None else g.gcd(f)
    return g


def strip(q):
    if not q:
        return q
    g = content(q)
    if g is not None and not all(d == 0 or pv[i] in ("n", "h") for i, d in enumerate(g.degrees())):
        q2, rr = divmod(q, g)
        if not rr:
            addguard(g)
            q = red(q2)
    return q


def psub(q, var, r, c):
    i = pv.index(var)
    e = q.degrees()[i]
    if e == 0:
        return q
    coeffs = [Rp.constant(0)] * (e + 1)
    for mono, co in q.to_dict().items():
        m = list(mono); k = m[i]; m[i] = 0
        coeffs[k] += Rp.from_dict({tuple(m): co})
    out = Rp.constant(0)
    pr, pc = [Rp.constant(1)], [Rp.constant(1)]
    for k in range(e):
        pr.append(red(pr[-1] * (-r)))
        pc.append(red(pc[-1] * c))
    for k in range(e + 1):
        if coeffs[k]:
            out += coeffs[k] * pr[k] * pc[e - k]
    return strip(red(out))


pending = [(l, strip(q)) for l, q in order]
residual = []
t0 = time.time()
while pending:
    lab, p = pending.pop(0)
    if not p:
        continue
    if only_base(p):
        residual.append((lab, p)); print(f"  {lab}: base-only {p}"); continue
    cands = (PP + AMP + JETS) if lab[0] in "MNAB" else (JETS + AMP + PP)
    done = False
    for var in cands:
        i = pv.index(var)
        if p.degrees()[i] != 1:
            continue
        c = p.derivative(var)
        if not only_base(c):
            continue
        r = red(p - c * Gp[var])
        if not unitlike(c):
            addguard(c)
        pending = [(l2, psub(q, var, r, c)) for l2, q in pending]
        residual = [(l2, psub(q, var, r, c)) for l2, q in residual]
        print(f"  {lab}: {var} pivot deg_T {c.degrees()[0]}", flush=True)
        done = True
        break
    if not done:
        residual.append((lab, p))
        print(f"  {lab}: residual {len(p)} terms vars={[nm for nm, d in zip(pv, p.degrees()) if d]}", flush=True)
residual = [(l, q) for l, q in residual if q]
print("elimination %.1fs" % (time.time() - t0))
print("guards (T-degree):", [g.degrees()[0] for g in guards])
for g in guards:
    if g.degrees()[0] <= 12:
        print("   ", g)
tag = f"scratch/M328B_elimpar_{which}_N{N}_{ROWS}_{sign}_{P}"
pickle.dump({"guards": [str(g) for g in guards], "res": [(l, str(q)) for l, q in residual], "pv": pv}, open(tag + ".pkl", "wb"))
print("residual:", [(l, len(q), [nm for nm, d in zip(pv, q.degrees()) if d]) for l, q in residual])
import os
if residual and not os.environ.get('SKIPSING'):
    used = sorted({nm for _, q in residual for nm, d in zip(pv, q.degrees()) if d} | {"T"}, key=pv.index)
    vs = [v for v in used if v != "T"] + ["T", "sT"]
    def tod(q):
        out = {}
        for mono, co in q.to_dict().items():
            e = dict(zip(pv, mono))
            out[tuple(e.get(v, 0) for v in vs)] = Fraction(int(co))
        return out
    gens = [tod(q) for _, q in residual]
    zz = tuple(0 for _ in vs)
    gens.append({tuple(1 if v in ("T", "sT") else 0 for v in vs): Fraction(1), zz: Fraction(P - 1)})
    if "n" in vs and "h" in vs:
        gens.append({tuple(1 if v in ("n", "h") else 0 for v in vs): Fraction(1), zz: Fraction(P - 1)})
    script = singular.ring(P, vs, "dp") + "\n" + singular.ideal(gens, vs, char=P, name="I0") + "\n"
    script += "ideal G = std(I0);\n" + singular.emit("one", "reduce(1,G)") + "\n"
    script += "ideal E = eliminate(G, " + "*".join(v for v in vs if v != "T") + ");\n" + singular.emit("E", "E") + "\n"
    script += "ideal F = factorize(E[1], 1);\n" + singular.emit("F", "F") + "\n"
    run = singular.run(script, timeout=900, max_rss_gb=2.5, cores="12-13")
    print("Singular ok", run.ok, run.summary()[:200] if not run.ok else "")
    if run.ok:
        print("reduce(1,G):", run.values["one"])
        print("E:", run.values["E"][:2000])
        print("factors of E[1]:", run.values["F"][:3000])
