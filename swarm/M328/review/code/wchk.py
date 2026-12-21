"""M328 referee. Independent check of M328's reflection structure in the M297 referee's chart (s = 1/k, X161's
complex-disk rows, chart_s.py), over F_p.  No M297 or M328 lane code is used.

The two ends P, Pbar with common profiles; jets at P are a + J b, at Pbar a - J b (J = sqrt(-1) mod p, Pbar uses -J).
Parts of each coefficient F (Riccati, Q, C, M, N, order m):  Re = (F_P + F_Pbar)/2,  Im = (F_P - F_Pbar)/(2J).

usage: wchk.py N T sign nval p mode [rows]
  T     : a/b (real T), ja/b (T = J a/b), t:<int> (T a residue mod p)
  sign  : '+' (T' = T) or '-' (T' = -T)
  nval  : 'sym' or an integer
  mode  : parity            -> rho-parity of every part, rho = (b -> -b, odd profiles -> -), with
                               weights for sign '-' (jet of weight w: odd part is the j^w-wrong one)
          fix               -> msolve on the even parts at rho-fixed points (odd variables 0)
          fixelim:<var>     -> same, elimination ideal in <var> (n or a profile)
          full              -> msolve on all parts (the two-end system)
          lemma             -> all parts + L*z - 1, L a random linear form in the odd variables (UNIT = Fix forced)
          lemmaeven         -> even parts with odd variables free, + L*z - 1
  ELIM=1 in the environment: exact linear elimination with constant (or n-monomial) pivots before msolve.
"""
import sys, os, time, random
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from chart_s import Chart, evaluate, load_rows, PROF, WEIGHT, sqrtm1
from flint import nmod_mpoly_ctx, fmpq_mpoly
from qslib import msolve

N = int(sys.argv[1]); tv = sys.argv[2]; sign = sys.argv[3]
nval = sys.argv[4] if sys.argv[4] == "sym" else int(sys.argv[4])
P = int(sys.argv[5]); mode = sys.argv[6]
ROWS = sys.argv[7] if len(sys.argv) > 7 else "QCMN"
J = sqrtm1(P)
TSYM = tv == "sym"
if TSYM:
    T = None
elif tv.startswith("t:"):
    T = int(tv[2:]) % P
else:
    a, b = map(int, tv.lstrip("j").split("/"))
    T = a * pow(b, -1, P) % P
    if tv.startswith("j"):
        T = T * J % P
ODDPROF = ["b11", "c21", "e31", "e13"]
jets = [f"{s}{i}" for i in range(1, N + 1) for s in "xpv"]
vs = list(PROF) + [f"{j}{q}" for j in jets for q in "ab"]
extra = []
if mode.startswith("lemma"):
    extra = ["z"]
vs += extra
if TSYM:
    vs += ["T", "sT"]
if nval == "sym":
    vs += ["n", "h"]
R = nmod_mpoly_ctx.get(vs, modulus=P)
G = dict(zip(vs, R.gens()))


def weight(jet):  # x_i, p_i weight i; v_i weight i+1 (T has weight 1)
    i = int(jet[1:])
    return i + (1 if jet[0] == "v" else 0)


if sign == "+":
    ODD = set(ODDPROF) | {j + "b" for j in jets}
else:
    ODD = set(ODDPROF) | {j + ("a" if weight(j) % 2 else "b") for j in jets}

rows = load_rows()
names = rows["names"]
from flint import fmpq_mpoly_ctx
Rq = fmpq_mpoly_ctx.get(names)
polys = {}
for s in ROWS:
    f = fmpq_mpoly(rows["rows"][s], Rq)
    polys[s] = {tuple(map(int, m)): int(c.p) * pow(int(c.q), -1, P) % P for m, c in f.to_dict().items()}

t0 = time.time()
if TSYM:
    T = G["T"]
coef = {}
for e, jv in (("", J), ("c", P - J)):
    Gd = dict(G)
    for j in jets:
        Gd[j + e] = G[j + "a"] + (J if e == "" else P - J) * G[j + "b"]
    Tv = T if (e == "" or sign == "+") else ((P - T) % P if not TSYM else -T)
    ch = Chart(R, Gd, N, jv, nval, Tv, suffix=e, pairs=False, P=P)
    ric = ch.riccati()
    assert ric[0] == 0
    for m in range(1, N + 1):
        coef[("R", m, e)] = ric[m]
    for s in ROWS:
        ser = evaluate(ch, polys[s], names, WEIGHT[s], False)
        for m, c in enumerate(ser):
            coef[(s, m, e)] = c
i2 = pow(2, -1, P); i2j = pow(2 * J, -1, P)
parts = {}
for (s, m, e), f in coef.items():
    if e:
        continue
    g = coef[(s, m, "c")]
    re_, im_ = (f + g) * i2, (f - g) * i2j
    if nval == "sym":
        nh = G["n"] * G["h"] - 1
        re_, im_ = re_ % nh, im_ % nh
    parts[f"{s}{m}r"] = re_
    parts[f"{s}{m}i"] = im_
print("built %.1fs; %d parts" % (time.time() - t0, len(parts)), flush=True)

rho = [-G[v] if v in ODD else G[v] for v in vs]
par = {}
for l, f in parts.items():
    if f == 0:
        par[l] = "0"; continue
    g = f.compose(*rho)
    par[l] = "+" if g == f else "-" if g == -f else "?"
if mode == "parity":
    for s in ["R"] + list(ROWS):
        print(s, " ".join(f"{m}:" + "".join(par.get(f"{s}{m}{q}", ".") + q for q in "ri") for m in range(N + 1)))
    print("parts without definite parity:", [l for l, v in par.items() if v == "?"])
    sys.exit(0)

zero = [R.constant(0) if v in ODD else G[v] for v in vs]
if mode.startswith("fix"):
    eqs = [(l, f.compose(*zero)) for l, f in parts.items() if par[l] == "+"]
    odd_nonzero = [l for l, f in parts.items() if par[l] == "-" and f.compose(*zero) != 0]
    print("odd parts not vanishing on Fix:", odd_nonzero)
    eqs = [(l, f) for l, f in eqs if f != 0]
elif mode == "lemmaeven":
    eqs = [(l, f) for l, f in parts.items() if par[l] == "+" and f != 0]
else:
    eqs = [(l, f) for l, f in parts.items() if f != 0]
if mode.startswith("lemma"):
    rnd = random.Random(int(os.environ.get("SEED", "1")))
    L = sum((rnd.randrange(1, P) * G[v] for v in sorted(ODD)), R.constant(0))
    eqs.append(("lemma", L * G["z"] - 1))
print("equations", len(eqs), flush=True)

eqs = [f for _, f in eqs]
if os.environ.get("ELIM"):
    t1 = time.time()
    keep = mode.split(":")[1] if ":" in mode else None
    pref = [v for v in vs if v[0] in "xpv" and v[1:-1].isdigit()][::-1] + list(PROF)
    pref = [v for v in pref if v != keep]
    pending, kept, solved = list(eqs), [], 0
    nh = G["n"] * G["h"] - 1 if nval == "sym" else None
    while pending:
        q = pending.pop(0)
        if q == 0:
            continue
        deg = dict(zip(vs, q.degrees()))
        done = False
        for v in pref:
            if deg.get(v, 0) != 1:
                continue
            c = q.derivative(v)
            cinv = None
            if c.is_constant():
                cinv = R.constant(pow(int(list(c.to_dict().values())[0]), -1, P))
            elif nval == "sym" and len(c) == 1:
                (mono, cc), = c.to_dict().items()
                ed = dict(zip(vs, mono))
                if all(x == 0 or w in ("n", "h") for w, x in ed.items()):
                    k = ed.get("n", 0) - ed.get("h", 0)
                    cinv = R.constant(pow(int(cc), -1, P)) * (G["h"] ** k if k >= 0 else G["n"] ** (-k))
            if cinv is None:
                continue
            val = -(q - c * G[v]) * cinv
            if nh is not None:
                val = val % nh
            args = [val if w == v else G[w] for w in vs]
            red_ = (lambda r: r % nh) if nh is not None else (lambda r: r)
            pending = [red_(r.compose(*args)) for r in pending]
            kept = [red_(r.compose(*args)) for r in kept]
            solved += 1; done = True
            break
        if not done:
            kept.append(q)
    eqs = [q for q in kept if q != 0]
    print("linear elimination: solved %d, residual %d, %.1fs" % (solved, len(eqs), time.time() - t1), flush=True)
if nval == "sym":
    eqs.append(G["n"] * G["h"] - 1)
if TSYM:
    eqs.append(G["T"] * G["sT"] - 1)
used = sorted({v for q in eqs for v, d in zip(vs, q.degrees()) if d}, key=vs.index)
keep = mode.split(":")[1] if ":" in mode else None
if keep:
    used = [v for v in used if v != keep] + [keep]
Ru = nmod_mpoly_ctx.get(used, modulus=P)
conv = [Ru.from_dict({tuple(m[vs.index(v)] for v in used): c for m, c in q.to_dict().items()}) for q in eqs]
tag = f"scratch/M328R_wchk_N{N}_{tv.replace('/', '_').replace(':', '')}_{sign}_n{nval}_{P}_{mode.replace(':', '_')}_{ROWS}"
path = tag + ".ms"
msolve.write_input(path, conv, P, used)
kw = dict(elim=len(used) - 1) if keep else {}
run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "600")), mode="g2", linalg=2,
                        cores=os.environ.get("CORES", "12-13"), max_rss_gb=float(os.environ.get("MSGB", "2.5")),
                        executable="/usr/bin/msolve", require_pass=False, **kw)
print(f"[wchk N={N} T={tv} sign={sign} n={nval} p={P} mode={mode} rows={ROWS}] vars {len(used)} msolve %.1fs"
      % (time.time() - t0), run.summary()[:200])
ans = run.answer
unit = (getattr(ans, "status", None) == "basis" and ans.is_unit) or "UNIT" in run.summary()[:40]
if keep and not unit:
    for bb in (getattr(ans, "basis", None) or ()):
        sb = str(bb)
        if all(v + "^" not in sb and not any(tok == v for tok in sb.replace("*", " ").replace("+", " ").replace("-", " ").split())
               for v in used[:-1]):
            print(f"   {keep}-poly:", sb[:300])
            import pickle
            pickle.dump(sb, open(path + ".elim.pkl", "wb"))
print("VERDICT", "UNIT (inconsistent)" if unit else "NOT UNIT (consistent)" if getattr(ans, "status", None) == "basis"
      else "NO ANSWER")
