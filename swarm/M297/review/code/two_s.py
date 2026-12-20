"""M297 referee. Two-end test in the independent chart (chart_s.py) on X161's rows, over F_p.

usage: two_s.py N rows Tnum/Tden|jTnum/Tden  sign  [pairs] [nval] [p]
  sign: '+' (T'=T), '-' (T'=-T), 'free' (T' an independent nonzero unknown), 'one' (one end only)
  pairs: 0 (no oscillators, 21) or 1 (all four pairs, growing and opposite, free amplitudes at each end)
Prints the msolve verdict (UNIT = inconsistent) and, with DIM=1, Singular's dimension."""
import sys, os, time
sys.path.insert(0, "swarm/M297/review/code")
sys.path.insert(0, ".")
from chart_s import Chart, evaluate, load_rows, PROF, WEIGHT, sqrtm1
from flint import nmod_mpoly_ctx, fmpq_mpoly_ctx
from qslib import msolve, singular
from fractions import Fraction

N = int(sys.argv[1]); ROWS = sys.argv[2]; tv = sys.argv[3]; sign = sys.argv[4]
pairs = len(sys.argv) > 5 and sys.argv[5] == "1"
nval = (sys.argv[6] if sys.argv[6] == "sym" else int(sys.argv[6])) if len(sys.argv) > 6 else 1
P = int(sys.argv[7]) if len(sys.argv) > 7 else 65537
J = sqrtm1(P)
imag = tv.startswith("j")
FT = None
if tv.startswith("f:"):
    FT = [int(c) % P for c in tv[2:].split(",")]
    T = None
elif tv.startswith("g"):
    from sympy.ntheory import sqrt_mod
    a, b = map(int, tv[1:].split("/"))
    gv = a * pow(b, -1, P) % P
    T = sqrt_mod(gv, P)
    assert T is not None, "g not a square mod p"
else:
    a, b = map(int, tv.lstrip("j").split("/"))
    T = a * pow(b, -1, P) % P
    if imag:
        T = T * J % P
ends = [""] if sign == "one" else ["", "c"]
SUB = os.environ.get("PAIRSET", "1234")
amps = [f"{g}{i}" for g in "GO" for i in range(1, 5) if str(i) in SUB] if pairs else []
NZ = [v for v in os.environ.get("NZ", "").split(",") if v]
for v in NZ:
    amps.append("z_" + v)
vs = list(PROF)
for e in ends:
    vs += [f"{s}{i}{e}" for i in range(1, N + 1) for s in "xpv"] + [a_ + e for a_ in amps]
if sign == "free":
    vs += ["Tc", "sTc"]
if FT is not None:
    vs += ["Tv"]
if nval == "sym":
    vs += ["n", "h"]
R = nmod_mpoly_ctx.get(vs, modulus=P)
G = dict(zip(vs, R.gens()))
rows = load_rows()
names = rows["names"]
Rq = fmpq_mpoly_ctx.get(names)
t0 = time.time()
polys = {}
for s in ROWS:
    f = Rq.from_dict({}) if False else None
    from flint import fmpq_mpoly
    f = fmpq_mpoly(rows["rows"][s], Rq)
    polys[s] = {tuple(map(int, m)): int(c.p) * pow(int(c.q), -1, P) % P for m, c in f.to_dict().items()}
print("rows parsed %.1fs" % (time.time() - t0), flush=True)
eqs = []
if FT is not None:
    T = G["Tv"]
for e in ends:
    jv = J if e == "" else P - J
    if e == "":
        Tv = T
    elif sign == "+":
        Tv = T
    elif sign == "-":
        Tv = (P - T) % P if FT is None else -T
    elif sign.startswith("T="):
        a2, b2 = map(int, sign[2:].split("/"))
        Tv = a2 * pow(b2, -1, P) % P
    else:
        Tv = G["Tc"]
    ch = Chart(R, G, N, jv, nval, Tv, suffix=e, pairs=pairs, P=P, subset=SUB)
    ric = ch.riccati()
    assert ric[0] == 0, ric[0]
    for m in range(1, N + 1):
        if ric[m] != 0:
            eqs.append(ric[m])
    for s in ROWS:
        ser = evaluate(ch, polys[s], names, WEIGHT[s], pairs)
        for m, c in enumerate(ser):
            if c != 0:
                eqs.append(c)
    print("end", repr(e), "expanded %.1fs" % (time.time() - t0), flush=True)
if sign == "free":
    eqs.append(G["Tc"] * G["sTc"] - 1)
for v in NZ:
    for e in ends:
        eqs.append(G[v + e] * G["z_" + v + e] - 1)
print("variables", len(vs), "equations", len(eqs), flush=True)
if os.environ.get("ELIM"):
    # exact linear elimination over F_p: solve an equation for a variable that occurs linearly with a nonzero
    # constant coefficient (all parameters are numbers here, so no guard is needed), substitute everywhere.
    t1 = time.time()
    order_pref = [v for v in vs if v[0] in "xpv" and v[1:2].isdigit()][::-1] + [v for v in vs if v[0] in "GO"] + list(PROF)
    pending = [q for q in eqs]
    kept = []
    solved = 0
    while pending:
        q = pending.pop(0)
        if q == 0:
            continue
        deg = dict(zip(vs, q.degrees()))
        done = False
        for v in order_pref:
            if deg.get(v, 0) != 1:
                continue
            c = q.derivative(v)
            cinv = None
            if c.is_constant():
                cinv = R.constant(pow(int(list(c.to_dict().values())[0]), -1, P))
            elif nval == "sym" and len(c) == 1:
                (mono, cc), = c.to_dict().items()
                ed = dict(zip(vs, mono))
                if all(e == 0 or w in ("n", "h") for w, e in ed.items()):
                    k = ed.get("n", 0) - ed.get("h", 0)
                    cinv = R.constant(pow(int(cc), -1, P)) * (G["h"] ** k if k >= 0 else G["n"] ** (-k))
            if cinv is None:
                continue
            rest = q - c * G[v]
            val = -rest * cinv
            if nval == "sym":
                val = val % (G["n"] * G["h"] - 1)
            args = [val if w == v else G[w] for w in vs]
            red_ = (lambda r: r % (G["n"] * G["h"] - 1)) if nval == "sym" else (lambda r: r)
            pending = [red_(r.compose(*args)) for r in pending]
            kept = [red_(r.compose(*args)) for r in kept]
            solved += 1
            done = True
            break
        if not done:
            kept.append(q)
    eqs = [q for q in kept if q != 0]
    if nval == "sym":
        eqs = [q % (G["n"] * G["h"] - 1) for q in eqs]
        eqs = [q for q in eqs if q != 0]
    print("linear elimination: solved %d, residual %d equations, %.1fs" % (solved, len(eqs), time.time() - t1), flush=True)
if nval == "sym":
    eqs.append(G["n"] * G["h"] - 1)
if FT is not None:
    eqs.append(sum((c * G["Tv"] ** i for i, c in enumerate(FT)), R.constant(0)))
tv = tv.replace(",", "_").replace(":", "")
tag = f"scratch/M297R_two_s_N{N}_{ROWS}_{tv.replace('/', '_')}_{sign.replace('/', '_').replace('=', '')}_{int(pairs)}{SUB if pairs else ''}{'_nz' + '_'.join(NZ) if NZ else ''}_n{nval}_{P}"
path = tag + ".ms"
msolve.write_input(path, eqs, P, vs)
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "800")), mode="g2", linalg=2,
                        cores=os.environ.get("CORES", "12-13"), max_rss_gb=float(os.environ.get("MSGB", "2.5")),
                        executable="/usr/bin/msolve", require_pass=False)
ans = run.answer
print(f"[two_s N={N} rows={ROWS} T={tv} sign={sign} pairs={int(pairs)} n={nval} p={P}] msolve %.1fs" % (time.time() - t0),
      run.summary()[:200])
unit = getattr(ans, "status", None) == "basis" and ans.is_unit
if os.environ.get("ELIMN") and not (unit or "UNIT" in run.summary()[:40]):
    vs2 = [v for v in vs if v not in ("n", "h")] + ["h", "n"]
    path2 = tag + "_elimn.ms"
    msolve.write_input(path2, eqs, P, vs2)
    r3 = msolve.run_msolve(path2, timeout=float(os.environ.get("MS_TIMEOUT", "800")), mode="g2", elim=len(vs2) - 1,
                           linalg=2, cores=os.environ.get("CORES", "12-13"), max_rss_gb=2.5,
                           executable="/usr/bin/msolve", require_pass=False)
    print("elimination to n:", r3.summary()[:150])
    bas = getattr(r3.answer, "basis", None) or ()
    for bb in bas:
        if all(ch_ not in str(bb) for ch_ in [v + "^" for v in vs2[:-1]]) and "n" in str(bb):
            print("   n-poly:", str(bb)[:400])
print("VERDICT", "UNIT (inconsistent)" if (unit or "UNIT" in run.summary()[:40]) else "NOT UNIT (consistent)" if getattr(ans, "status", None) == "basis" else "NO ANSWER", "pairs", SUB if pairs else "-", "nz", NZ)
unit = unit or "UNIT" in run.summary()[:40]
if os.environ.get("DIM") and not unit:
    gens = []
    for q in eqs:
        gens.append({tuple(map(int, m)): Fraction(int(c)) for m, c in q.to_dict().items()})
    script = singular.ring(P, vs, "dp") + "\n" + singular.ideal(gens, vs, char=P, name="I0") + "\n"
    script += "ideal G = std(I0);\n" + singular.emit("dim", "dim(G)") + "\n"
    r2 = singular.run(script, timeout=1200, max_rss_gb=2.5, cores=os.environ.get("CORES", "12-13"))
    print("Singular dim:", r2.values.get("dim") if r2.ok else r2.summary())
