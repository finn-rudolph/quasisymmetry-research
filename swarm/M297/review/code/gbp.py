"""M297. Consistency of the local end system over F_p, with T, n fixed; optionally the conjugate end too.

usage: gbp.py N T_kind T_num/T_den [pairs] [double]
  T_kind: 'real' (T = value) or 'imag' (T = j*value).
  pairs:  '0' none (21), or '1' first pair with growing lam and opposite O (25 type).
  double: '1' adds the conjugate end: j -> -j, T -> conj T, own jets (and own pair amplitudes), common profiles.
Over F_p, p = 65537, j = 256 (j^2 = -1)."""
import sys, time
sys.path.insert(0, "swarm/M297/review/code")
sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx, fmpq
from qslib import singular
from fractions import Fraction

P = 65537
JV = 256
import os
NVAL = int(os.environ.get("NVAL", "1"))
N = int(sys.argv[1])
kind = sys.argv[2]
num, den = map(int, sys.argv[3].split("/"))
pairs_kind = sys.argv[4] if len(sys.argv) > 4 else "0"
double = len(sys.argv) > 5 and sys.argv[5] == "1"
ROWS = sys.argv[6] if len(sys.argv) > 6 else "QCMNAB"
extra = {"0": [], "1": ["lam", "O"], "2": ["lam", "O", "be", "ga", "al", "alo", "F3"]}[pairs_kind]
GVAL = None
if kind == "g":
    GVAL = fmpq(num, den)
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"]
vars_ = ["j", "T", "n", "h"] + extra + PROF + unk
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
pairs = {}
if pairs_kind == "1":
    j, n, lam, O = G["j"], G["n"], G["lam"], G["O"]
    # (a,b) = (jn,-n) lam / t + (jn, n) O t  ; lifts = value * t
    pairs = {"a": (1, [j * n * lam, R.constant(0), j * n * O]),
             "b": (1, [-n * lam, R.constant(0), n * O])}
if pairs_kind == "2":
    j, n = G["j"], G["n"]
    z = R.constant(0)
    lam, O, be, ga, al, alo, F3 = [G[v] for v in extra]
    # growing (j,-1)/t^m, opposite (j,1) t^m for index m; lifts = value * t^m
    pairs = {"a": (1, [j * n * lam, z, j * n * O]), "b": (1, [-n * lam, z, n * O]),
             "c": (2, [j * be, z, z, z, j * ga]), "d": (2, [-be, z, z, z, ga]),
             "a3": (1, [j * al, z, j * alo]), "b3": (1, [-al, z, alo]),
             "c3": (3, [j * F3]), "d3": (3, [-F3])}
t0 = time.time()
S, eqs = expand(R, G, N, pairs=pairs, verbose=False, rows=ROWS)
print("expanded %.1fs" % (time.time() - t0), flush=True)
eql = [c for ser in eqs.values() for c in ser if c]
# low-order coefficients must not be negative orders; evaluate() asserts that.


def to_fp(c):
    f = Fraction(int(c.p), int(c.q))
    return f.numerator * pow(f.denominator, -1, P) % P


Tval = Fraction(num, den)
names = list(R.names())
fixed = {"j": None, "n": 1, "h": 1}
copies = [(JV, unk, extra)]
if double:
    copies.append((P - JV, [u + "c" for u in unk], [e + "c" for e in extra]))
allv = []
for _, u2, e2 in copies:
    allv += u2 + e2
allv = PROF + sorted(set(allv), key=allv.index)
if kind in ("sym", "symi", "g"):
    allv = allv + ["T", "sT"]
gens = []
for jv, u2, e2 in copies:
    rename = dict(zip(unk + extra, u2 + e2))
    tv = Tval if kind == "real" else None
    for p in eql:
        terms = {}
        for mono, c in p.to_dict().items():
            e = dict(zip(names, map(int, mono)))
            coef = to_fp(c)
            coef = coef * pow(jv, e["j"], P) % P
            coef = coef * pow(NVAL, e["n"], P) * pow(pow(NVAL, -1, P), e["h"], P) % P
            if kind == "sym":
                pass
            elif kind == "g":
                if jv != JV and GVAL < 0:
                    coef = coef * pow(P - 1, e["T"], P) % P
            elif kind == "symi":
                if jv != JV:
                    coef = coef * pow(P - 1, e["T"], P) % P
            elif kind == "real":
                coef = coef * pow(to_fp(fmpq(num, den)), e["T"], P) % P
            else:  # T = j*value at this end; conj end has T = -j*value i.e. same formula with its own j
                coef = coef * pow(jv * to_fp(fmpq(num, den)) % P, e["T"], P) % P
            inv = {v: k for k, v in rename.items()}
            key = tuple(0 if vv == "sT" else e.get(inv.get(vv, vv), 0) for vv in allv)
            terms[key] = int((terms.get(key, 0) + int(coef)) % P)
        terms = {k: v for k, v in terms.items() if v}
        if terms:
            gens.append(terms)
if kind in ("sym", "symi", "g"):
    gens.append({tuple(1 if vv in ("T", "sT") else 0 for vv in allv): 1, tuple(0 for vv in allv): P - 1})
if kind == "g":
    gens.append({tuple(2 if vv == "T" else 0 for vv in allv): 1, tuple(0 for vv in allv): (P - to_fp(GVAL)) % P})
print("variables", len(allv), "equations", len(gens), flush=True)
script = singular.ring(P, allv, "dp") + "\n"
script += singular.ideal([{k: Fraction(v) for k, v in g.items()} for g in gens], allv, char=P, name="I0") + "\n"
script += "option(redSB);\nideal G = std(I0);\n"
script += singular.emit("one", "reduce(1,G)") + "\n" + singular.emit("dim", "dim(G)") + "\n"
script += singular.emit("size", "size(G)") + "\n"
if kind in ("sym", "symi"):
    script += "ideal E = eliminate(G, " + "*".join(v for v in allv if v != "T") + ");\n"
    script += singular.emit("elim", "E") + "\n"
t0 = time.time()
run = singular.run(script, timeout=1500, max_rss_gb=2.5, cores="12-13")
print(f"[N={N} T={kind} {num}/{den} pairs={pairs_kind} double={double} rows={ROWS}] ok={run.ok} {time.time()-t0:.1f}s")
if not run.ok:
    print(run.summary())
    sys.exit(3)
print("reduce(1,G) =", run.values["one"], " dim =", run.values["dim"], " size =", run.values["size"])
if kind in ("sym", "symi"):
    print("elimination ideal in T:", run.values["elim"][:4000])
