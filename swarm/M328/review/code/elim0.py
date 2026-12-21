"""M328. Guarded elimination over Q[T,n,h] on the Weil-restricted one-end system of 21 (char 0).

usage: elim0.py N sign mode
  mode 'even': R,Q,C both parts + Re M_m, Im N_m (the rho-even half of M,N)
  mode 'fix' : rho-fixed locus (odd variables = 0), even equations only
  mode 'full': all parts of all rows (odd M,N parts solve the remaining odd variables)
Each step solves one equation for one variable whose coefficient lies in Q[T,n,h]; non-unit pivots are guards.
Prints every solve with its factored pivot; pickles the residual."""
import sys, time, pickle
sys.path.insert(0, "swarm/M328/review/code")
from weil import load, todict
from flint import fmpq_mpoly_ctx, fmpq

N, sign, mode = int(sys.argv[1]), sys.argv[2], sys.argv[3]
R, E = load(f"scratch/M328R_weil_N{N}_QCMN_{sign}.pkl")
names = list(R.names())
G = dict(zip(names, R.gens()))
tv = names[0]
ODD = {"b11", "c21", "e31", "e13"} | {v for v in names if v[0] in "XUV" and v.endswith("i")}
base = {tv, "n", "h"}
bidx = [names.index(b) for b in base]
nh = G["n"] * G["h"] - 1


def red(f):
    return f % nh


def even_lab(l):
    s, part = l[0], l[-1]
    return (part == "r") if s in "RQCM" else (part == "i")


labs = []
for m in range(0, N + 1):
    for s in "RQCMN":
        for part in "ri":
            l = f"{s}{m}{part}"
            if l in E and (mode == "full" or s in "RQC" and mode == "even" or even_lab(l)):
                labs.append(l)
eqs = []
for l in labs:
    f = E[l]
    if mode == "fix":
        f = f.compose(*[R.constant(0) if v in ODD else G[v] for v in names])
    if f:
        eqs.append((l, red(f)))

PROFPREF = ["b20", "b11", "c30", "c21", "I2", "pp", "c12", "e22", "e31", "e13", "e40", "I4", "pp2", "e04", "b02"]


def only_base(c):
    return all(d == 0 for i, d in enumerate(c.degrees()) if i not in bidx)


def unitlike(c):
    return len(c) == 1 and all(d == 0 or names[i] in ("n", "h") for i, d in enumerate(c.degrees()))


guards = []


def addguard(c, why):
    fl = c.factor()[1]
    for fac, _ in fl:
        if not all(d == 0 or names[i] in ("n", "h") for i, d in enumerate(fac.degrees())):
            if all(fac != g for g, _ in guards):
                guards.append((fac, why))


def content(q):
    groups = {}
    for mono, co in q.to_dict().items():
        key = tuple(d if i not in bidx else 0 for i, d in enumerate(mono))
        mm = tuple(d if i in bidx else 0 for i, d in enumerate(mono))
        groups.setdefault(key, {})[mm] = co
    g = None
    for dct in groups.values():
        f = R.from_dict(dct)
        g = f if g is None else g.gcd(f)
    return g


def strip(q, why):
    if not q:
        return q
    g = content(q)
    if g is not None and not all(d == 0 or names[i] in ("n", "h") for i, d in enumerate(g.degrees())):
        q2, rr = divmod(q, g)
        if not rr:
            addguard(g, "content " + why)
            q = red(q2)
    return normalize(q)


def normalize(q):
    """Divide by the rational content and by the n,h-monomial content (n is a unit)."""
    if not q:
        return q
    from math import gcd
    num, den = 0, 1
    for c in q.coeffs():
        num = gcd(num, int(c.p)); den = den * int(c.q) // gcd(den, int(c.q))
    q = q * fmpq(den, num)
    tc = q.term_content()
    dd = tc.degrees()
    ni, hi = names.index("n"), names.index("h")
    if dd[ni] or dd[hi]:
        mono = [0] * len(names); mono[ni] = dd[ni]; mono[hi] = dd[hi]
        q = q.compose(*[G[v] for v in names])  # no-op copy
        q = divmod(q, R.from_dict({tuple(mono): 1}))[0]
    return q


def psub(q, var, r, c, why):
    i = names.index(var)
    e = q.degrees()[i]
    if e == 0:
        return q
    coeffs = [R.constant(0)] * (e + 1)
    for mono, co in q.to_dict().items():
        m = list(mono); k = m[i]; m[i] = 0
        coeffs[k] += R.from_dict({tuple(m): co})
    out = R.constant(0)
    pr, pc = [R.constant(1)], [R.constant(1)]
    for k in range(e):
        pr.append(red(pr[-1] * (-r)))
        pc.append(red(pc[-1] * c))
    for k in range(e + 1):
        if coeffs[k]:
            out += coeffs[k] * pr[k] * pc[e - k]
    return strip(red(out), why)


import os
PROTECT = set(os.environ.get("PROTECT", "").split(",")) - {""}
TAG = os.environ.get("TAG", "")


def cands(lab):
    s, m = lab[0], int(lab[1:-1])
    part = lab[-1]
    if s in "RQC":
        jet = {"R": "X", "Q": "U", "C": "V"}[s]
        p = part
        first = [f"{jet}{m}{p}", f"{jet}{m}r", f"{jet}{m}i"]
        rest = [f"{a}{k}{q}" for k in range(N, 0, -1) for a in "XVU" for q in "ri"]
        return [v for v in first + rest + PROFPREF if v in names and v not in PROTECT]
    return [v for v in [v for v in PROFPREF if v in names] + [f"{a}{k}{q}" for k in range(N, 0, -1) for a in "XVU" for q in "ri"]
            if v not in PROTECT]


def fmt(c):
    fl = c.factor()
    return f"{fl[0]} * " + " * ".join(f"({f})^{e}" if e > 1 else f"({f})" for f, e in fl[1])


pending = [(l, strip(q, l)) for l, q in eqs]
residual = []
t0 = time.time()
solves = []
while pending:
    lab, p = pending.pop(0)
    if not p:
        print(f"  {lab}: 0", flush=True)
        continue
    if only_base(p):
        residual.append((lab, p)); print(f"  {lab}: BASE-ONLY {fmt(p)}"); continue
    done = False
    for var in cands(lab):
        i = names.index(var)
        if p.degrees()[i] != 1:
            continue
        c = p.derivative(var)
        if not only_base(c):
            continue
        r = red(p - c * G[var])
        if not unitlike(c):
            addguard(c, f"{lab}->{var}")
        print(f"  {lab}: {var} pivot {fmt(c)}   [{len(p)} terms]", flush=True)
        solves.append((lab, var, str(c)))
        pending = [(l2, psub(q, var, r, c, l2)) for l2, q in pending]
        residual = [(l2, psub(q, var, r, c, l2)) for l2, q in residual]
        done = True
        break
    if not done:
        residual.append((lab, p))
        print(f"  {lab}: RESIDUAL {len(p)} terms vars={[nm for nm, d in zip(names, p.degrees()) if d]}", flush=True)
residual = [(l, q) for l, q in residual if q]
print("elimination %.1fs" % (time.time() - t0))
print("guards:")
for g, why in guards:
    print("   ", g, "   from", why)
for l, q in residual:
    degs = {nm: d for nm, d in zip(names, q.degrees()) if d}
    mx = max(max(abs(int(c.p)), int(c.q)) for c in q.to_dict().values())
    print("residual", l, len(q), "terms", degs, "max digits", len(str(mx)))
pickle.dump({"vars": names, "res": [(l, todict(q)) for l, q in residual], "guards": [str(g) for g, _ in guards],
             "solves": solves}, open(f"scratch/M328R_elim0_N{N}_{sign}_{mode}{TAG}.pkl", "wb"))
