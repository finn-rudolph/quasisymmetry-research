"""M328. 25 (all pairs) at a sample g, mod p, n symbolic: which parts carry the contradiction?

usage: e25.py weil25_pickle T0num/T0den p mode [rows]
  mode 'all' : every part of every row in `rows` (default QCMNAB) and R
  mode 'even': R,Q,C both parts + the rho-even parts of the other rows
  mode 'fix' : odd variables set to 0, even parts only
  mode 'list:<labels>': R,Q,C both parts + the listed parts
Odd variables: b11,c21,e31,e13, the imaginary jets, and for each amplitude the part that makes all equations of
order <= 2 of definite parity (searched).  Unit-pivot linear elimination, then msolve -l 44 on the residual."""
import sys, os, time, itertools
sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from weil import load
from flint import nmod_mpoly_ctx
from qslib import msolve

path, tv, P, mode = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
ROWS = sys.argv[5] if len(sys.argv) > 5 else "QCMNAB"
R, E = load(path)
names = list(R.names()); G = dict(zip(names, R.gens()))
AM = ["lam", "O", "be", "ga", "al", "alo", "F3", "F3o"]
base_odd = {"b11", "c21", "e31", "e13"} | {v for v in names if v[0] in "XUV" and v[1:-1].isdigit() and v.endswith("i")}
low = [l for l in E if int(l[1:-1]) <= int(os.environ.get("PARORD", "4")) and len(E[l]) < 4000]


def parity_ok(odd, labs):
    sub = [-G[v] if v in odd else G[v] for v in names]
    par = {}
    for l in labs:
        f = E[l]; g = f.compose(*sub)
        if g == f:
            par[l] = 1
        elif g == -f:
            par[l] = -1
        else:
            return None
    return par


best = base_odd | {a + "i" for a in AM}   # verified through order 6 (par25.py): imaginary parts of amplitudes odd
print("odd amplitude parts: imaginary parts of", AM)
for choice in ([] if True else itertools.product("ri", repeat=len(AM))):
    odd = base_odd | {a + c for a, c in zip(AM, choice)}
    if parity_ok(odd, low) is not None:
        best = odd
        print("amplitude odd parts:", [a + c for a, c in zip(AM, choice)], flush=True)
        break
if best is None:
    print("no parity assignment found"); sys.exit(3)
par = parity_ok(best, list(E))
if par is None:
    print("parity fails at higher order"); sys.exit(3)
ODD = best
a, b = map(int, tv.split("/")); T0 = a * pow(b, -1, P) % P
pv = [v for v in names if v != names[0]]
Rp = nmod_mpoly_ctx.get(pv, modulus=P)
Gp = dict(zip(pv, Rp.gens()))
nh = Gp["n"] * Gp["h"] - 1


def conv(f, kill_odd=False):
    dd = {}
    for m, c in f.to_dict().items():
        if kill_odd and any(e and names[i] in ODD for i, e in enumerate(m)):
            continue
        co = int(c.p) * pow(int(c.q), -1, P) * pow(T0, m[0], P) % P
        dd[tuple(m[1:])] = (dd.get(tuple(m[1:]), 0) + co) % P
    return Rp.from_dict({k: v for k, v in dd.items() if v}) % nh


N = int(os.environ.get("MAXORD", max(int(l[1:-1]) for l in E)))
labs = []
for m in range(N + 1):
    for s in "R" + ROWS:
        for part in "ri":
            l = f"{s}{m}{part}"
            if l not in E:
                continue
            ev = par[l] == 1
            if mode in ("all", "lemma") or (mode == "even" and (s in "RQC" or ev)) or (mode == "fix" and ev) or \
               (mode.startswith("list:") and (s in "RQC" or l in mode[5:].split(","))):
                labs.append(l)
drop = set(os.environ.get("DROP", "").split(",")) - {""}
labs = [l for l in labs if l not in drop]
eqs = [(l, conv(E[l], mode == "fix")) for l in labs]
if os.environ.get("NVAL"):   # a slice n = NVAL (CLAIM on a slice only)
    nv = int(os.environ["NVAL"])
    eqs = [(l, f.compose(*[Rp.constant(nv) if v == "n" else Rp.constant(pow(nv, -1, P)) if v == "h" else Gp[v]
                             for v in pv])) for l, f in eqs]
eqs = [(l, f) for l, f in eqs if f]
bidx = [pv.index("n"), pv.index("h")]


def unit(c):
    return len(c) == 1 and all(d == 0 for i, d in enumerate(c.degrees()) if i not in bidx)


def inv(c):
    (mono, co), = c.to_dict().items()
    return Rp.constant(pow(int(co), -1, P)) * Gp["h"] ** mono[bidx[0]] * Gp["n"] ** mono[bidx[1]]


order = sorted([v for v in pv if v not in ("n", "h")],
               key=lambda v: (0 if v[0] in "XUV" and v[1:-1].isdigit() else 1 if v[:-1] in AM else 2,
                              -int(v[1:-1]) if v[0] in "XUV" and v[1:-1].isdigit() else 0))
pending = list(eqs); residual = []
t0 = time.time()
while pending:
    lab, f = pending.pop(0)
    if not f:
        continue
    done = False
    for v in (order if lab[0] in "RQC" else order[::-1]):
        i = pv.index(v)
        if f.degrees()[i] != 1:
            continue
        c = f.derivative(v)
        if not unit(c):
            continue
        val = (-(f - c * Gp[v]) * inv(c)) % nh
        sub = [val if w == v else Gp[w] for w in pv]
        pending = [(l2, q.compose(*sub) % nh) for l2, q in pending]
        residual = [(l2, q.compose(*sub) % nh) for l2, q in residual]
        done = True
        break
    if not done:
        residual.append((lab, f))
residual = [(l, q) for l, q in residual if q]
extra = []
if mode == "lemma":
    # V(all) inside Fix?  add L*s - 1 for a random linear form L in the odd variables still present (w.h.p. test)
    import random
    random.seed(1)
    oddv = [v for v in pv if v in ODD and any(q.degrees()[pv.index(v)] for _, q in residual)]
    print("odd variables left in the residual:", oddv)
    Rs = nmod_mpoly_ctx.get(pv + ["s_"], modulus=P)
    Gs = dict(zip(pv + ["s_"], Rs.gens()))
    L = sum((Rs.constant(random.randrange(1, P)) * Gs[v] for v in oddv), Rs.constant(0))
    residual = [(l, Rs.from_dict({tuple(m) + (0,): c for m, c in q.to_dict().items()})) for l, q in residual]
    residual.append(("L", L * Gs["s_"] - 1))
    pv = pv + ["s_"]
    nh = Gs["n"] * Gs["h"] - 1
used = sorted({v for _, q in residual for v, d in zip(pv, q.degrees()) if d} | {"n", "h"}, key=pv.index)
print(f"mode {mode}: {len(labs)} parts; elimination %.1fs; residual {len(residual)} eqs in {len(used)} vars:" % (time.time() - t0),
      [l for l, _ in residual], flush=True)
Rv = nmod_mpoly_ctx.get(used, modulus=P)
polys = [Rv.from_dict({tuple(m[pv.index(v)] for v in used): c for m, c in q.to_dict().items()})
         for q in [q for _, q in residual] + [nh]]
mpath = f"scratch/M328R_e25_{os.path.basename(path)[:-4]}_{a}_{b}_{P}_{mode[:20].replace(':','_').replace(',','_')}.ms"
msolve.write_input(mpath, polys, P, used)
run = msolve.run_msolve(mpath, timeout=float(os.environ.get("MS_TIMEOUT", "300")), mode="g2", linalg=44, cores="12-13",
                        max_rss_gb=2.5, executable="/usr/bin/msolve", require_pass=False)
bb = list(getattr(run.answer, "basis", None) or ())
print("UNIT" if len(bb) == 1 and str(bb[0]).strip() in ("1", "-1") else "NOT UNIT", run.summary()[:200])
