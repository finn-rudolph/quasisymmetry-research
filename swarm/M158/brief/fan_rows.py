"""M158 brief writer, first test, part 2: the w-fan of the D-regular block at a curve place, from the raw rows.

Engine: the X78 continuation referee's face engine (swarm/X78/review/cont/wall/own_engine.py, make_face), the same
engine that produced M154's faces_hsym.txt, but keeping ALL T-layers up to N (not only the first nonzero one) and the
Z-degree of every monomial.  In face mode x, the l-jets and the Z-jets (Z = T z, Z_k = D^k Z) are exact symbols,
Dx = h - x^2 + b T Z (level two), b = beta.  A polarized row is a Laurent polynomial in T; group its monomials by
(j, k) = (total Z-degree, T-exponent).  At a D-regular place with nu(z) = -w (units nu(T)), Z_k has order 1 - w, so a
group has order k + j(1 - w).  For each w the initial form of the row is the sum of the groups of least order.
Curve place: residue derivation 0, so l_k -> 0 (k >= 1), l_0 -> L, x -> X, Z_k/Z -> ((w - 1)L/2)^k; X^2 = h except
at w = 2 (there h = X^2 - b A, A = lim T^(w-1) Z ... = lim TZ/T^(2-w)); normalize X = 1.
Cones of the w-line: the breakpoints of all rows' lower hulls, and the open intervals between them, w <= 2 (level
two), plus z == 0 (j = 0 groups only).  Each cone: Groebner basis of the initial forms in Q[profiles, b, L, w, A]
(guards b, A, L... as stated), profile-free part printed.
Usage: swarm/sw run M158 swarm/M158/brief/fan_rows.py N [comma-separated subset of the 13 rows]
"""
import sys, time
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
import sympy as sp
from own_engine import load_raw, polarized, make_face, evaluate

N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
t0 = time.time()
raw = load_raw()
pol = polarized(raw)
ctx = make_face(N=N)
R = ctx["R"]
names = list(R.names())
zidx = [i for i, n in enumerate(names) if n.startswith("Z")]
keys = ["C3", "L4_W11", "W30", "W31"] + [f"H3{v}" for v in range(4)] + [f"H4{v}" for v in range(5)]
if len(sys.argv) > 2:                      # optional subset of rows, e.g. C3,L4_W11,W30,W31,H30,H40
    keys = sys.argv[2].split(",")

# upper bound for the Z-degree of a row: from the raw monomials, Q_j / Qb_j have Z-degree <= j + 1 (one Z per D
# through Dx = ... + bTZ, one per spin factor), g0, gb0, K, u have none.
def zdeg_bound(rname):
    best = 0
    for c, mon in raw[rname]:
        s = 0
        for vname, e in mon:
            if vname.startswith("Q"):
                s += (int(vname[-1]) + 1) * e
        best = max(best, s)
    return best

groups = {}
for key in keys:
    s = evaluate(ctx, raw, pol[key])
    G = {}
    for i, c in enumerate(s.c):
        if not c:
            continue
        k = s.m + i
        for exps, coef in c.to_dict().items():
            j = int(sum(int(exps[t]) for t in zidx))
            k = int(k)
            G.setdefault((j, k), []).append((exps, coef))
    jb = max(zdeg_bound(rn) for rn, _ in pol[key])
    groups[key] = (G, s.m, jb)
    pts = sorted(G)
    print(f"{key:7s} T-range [{s.m}, {s.m + N}]  Z-degree bound {jb}  points (j,k): {pts}", flush=True)
print(f"engine: {time.time() - t0:.1f} s", flush=True)

W = sp.Symbol('w')
def order(pt, wv):
    j, k = pt
    return k + j * (1 - wv)

# breakpoints: w where two points of one row tie at the least order, w <= 2

def initial(G, wv, zfree=False):
    pts = [p for p in G if (p[0] == 0 or not zfree)]
    if not pts:
        return None, None
    mo = min(order(p, wv) for p in pts)
    return mo, [p for p in pts if order(p, wv) == mo]

bps = set()
for key, (G, m, jb) in groups.items():
    pts = list(G)
    for a in pts:
        for b_ in pts:
            if a[0] != b_[0]:
                wv = 1 + Fraction(b_[1] - a[1], b_[0] - a[0])     # k_a + j_a(1-w) = k_b + j_b(1-w)
                if wv <= 2:
                    # a true breakpoint of this row's lower hull: both points attain the least order at wv
                    mo = min(order(p, wv) for p in pts)
                    if order(a, wv) == mo and order(b_, wv) == mo:
                        bps.add(wv)
bps = sorted(bps)
print("breakpoints w of the rows' lower hulls (w <= 2):", [str(b) for b in bps])

# truncation check: every point not computed has k >= m + N + 1 and j <= jb; it cannot beat the minimum if
# m + N + 1 + j(1-w) > min order for all j in [0, jb].
def trunc_ok(G, m, jb, wv, zfree=False):
    mo, _ = initial(G, wv, zfree)
    floor = min(m + N + 1 + j * (1 - wv) for j in range(0, (0 if zfree else jb) + 1))
    return mo is not None and floor > mo

# cones: breakpoints that are true breakpoints of some row's lower hull, and intervals
test_w = []
cand = sorted(set(bps) | {Fraction(2)})
lo = cand[0] - 1
test_w.append(("w < %s" % cand[0], lo))
for a, b_ in zip(cand, cand[1:]):
    test_w.append((f"w = {a}", a))
    test_w.append((f"{a} < w < {b_}", (a + b_) / 2))
test_w.append((f"w = {cand[-1]}", cand[-1]))

X, L, A, b, h = sp.symbols("X L A b h")
syms = {n: sp.Symbol(n) for n in names}
prof = [syms[n] for n in names if n not in ("x", "b", "h") and not n.startswith("l") and not n.startswith("Z")]

def to_expr(terms):
    out = 0
    for exps, coef in terms:
        t = sp.Rational(int(coef.p), int(coef.q))
        for n, e in zip(names, exps):
            if e:
                t *= syms[n] ** e
        out += t
    return out

def residue_subs(wsym, at_two):
    sub = {syms["x"]: 1, syms["b"]: b}
    sub[syms["h"]] = (1 - b * A) if at_two else 1
    sub[syms["l0"]] = L
    for kk in range(1, 9):
        sub[syms[f"l{kk}"]] = 0
    for kk in range(9):
        sub[syms[f"Z{kk}"]] = A * ((wsym - 1) * L / 2) ** kk
    return sub

def solve(label, eqs, wfixed):
    eqs = [sp.numer(sp.together(sp.expand(e))) for e in eqs]
    eqs = [e for e in eqs if e != 0]
    y = sp.Symbol('y')
    guards = [y * b * A - 1] if not label.startswith("z == 0") else [y * b - 1]
    gens = prof + [y, b, A, L] + ([] if wfixed else [W])
    Gb = sp.groebner(eqs + guards, *gens, order='lex')
    free = [g for g in Gb.exprs if not (g.free_symbols & (set(prof) | {y}))]
    return Gb, free

print()
for label, wv in [("z == 0", None)] + test_w:
    zfree = wv is None
    wnum = Fraction(-10) if zfree else wv
    eqs, info, ok = [], [], True
    wsym = W if (not zfree and label.count("<") == 2) else (sp.Rational(wv.numerator, wv.denominator) if not zfree else W)
    if label.startswith("w <"):
        wsym = W
    for key, (G, m, jb) in groups.items():
        mo, pts = initial(G, wnum, zfree)
        ok &= trunc_ok(G, m, jb, wnum, zfree)
        expr = sum(to_expr(G[p]) for p in pts)
        e = sp.expand(expr.subs(residue_subs(wsym, wnum == 2), simultaneous=True))
        jmin = min(p[0] for p in pts)
        if e != 0 and jmin:
            e = sp.expand(sp.cancel(e / A ** jmin))
        info.append(f"{key}:{sorted(pts)}{'' if e != 0 else '(=0)'}")
        eqs.append(e)
    print(f"== cone {label}  (test point w = {wnum})  truncation {'OK' if ok else 'NOT OK'}")
    print("   initial groups:", "; ".join(info))
    try:
        Gb, free = solve(label, eqs, wfixed=(wsym != W))
        print("   profile-free part of the lex basis:", [str(sp.factor(f)) for f in free] if free else "-",
              flush=True)
    except Exception as ex:
        print("   solve failed:", ex, flush=True)
    if label.startswith("w <") or label.count("<") == 2:
        pass
print(f"total {time.time() - t0:.1f} s")
