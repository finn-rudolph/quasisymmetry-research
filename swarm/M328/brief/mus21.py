"""M328 brief, first test. Which coefficients of the rows give the two-end contradiction in 21?

Two conjugate ends of 21 (no pairs) in M297's chart (swarm/M297/code/local.py), at a fixed sample (T, n), over F_p.
Each row coefficient F_m is taken at P (j) and at the conjugate end (-j, own jets); its "real" and "imaginary"
parts are Re = F(P) + F(Pbar), Im = (F(P) - F(Pbar))/j (an invertible recombination of the two ends).
A deletion filter (msolve UNIT tests) then finds a minimal inconsistent subset of these labelled parts.

usage: mus21.py N rows T(num/den, or jnum/den for T'=-T) n [order] [p]
  order: 'hi' (try to delete high orders first) or 'lo' (low orders first); R, Q, C are tried last.
"""
import sys, os, time
sys.path.insert(0, "swarm/M297/code")
sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx
from qslib import msolve

N, ROWS, tv, nv = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4])
ORD = sys.argv[5] if len(sys.argv) > 5 else "hi"
P = int(sys.argv[6]) if len(sys.argv) > 6 else 65537
JV = next(x for x in range(2, P) if x * x % P == P - 1)
imag = tv.startswith("j")
a, b = map(int, tv.lstrip("j").split("/"))
Tval = a * pow(b, -1, P) % P
if imag:
    Tval = Tval * JV % P
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"]
vars_ = ["j", "T", "n", "h"] + PROF + unk
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
t0 = time.time()
S, eqs = expand(R, G, N, rows=ROWS, pairs={}, verbose=False)
print("expanded %.1fs" % (time.time() - t0), flush=True)
pv = PROF + unk + [u + "c" for u in unk]
Rp = nmod_mpoly_ctx.get(pv, modulus=P)
names = list(R.names())


def to_p(f, copy):
    """copy 0: j -> JV, T -> Tval; copy 1: j -> -JV, T -> Tval (sign +) or -Tval (T imaginary, T' = -T = conj)."""
    d = {}
    jv = JV if copy == 0 else P - JV
    tt = Tval if (copy == 0 or not imag) else (P - Tval) % P
    for mono, c in f.to_dict().items():
        e = dict(zip(names, map(int, mono)))
        co = int(c.p) * pow(int(c.q), -1, P) % P
        co = co * pow(jv, e["j"], P) * pow(tt, e["T"], P) * pow(nv, e["n"], P) * pow(pow(nv, -1, P), e["h"], P) % P
        key = [0] * len(pv)
        for nm, k in e.items():
            if k and nm not in ("j", "T", "n", "h"):
                key[pv.index(nm + ("c" if copy == 1 and nm in unk else ""))] += k
        key = tuple(key)
        d[key] = (d.get(key, 0) + co) % P
    return Rp.from_dict({k: v for k, v in d.items() if v})


inv2, invj = pow(2, -1, P), pow(JV, -1, P)
labelled = []
for s in ["R"] + list(ROWS):
    for m, f in enumerate(eqs[s]):
        if not f:
            continue
        f0, f1 = to_p(f, 0), to_p(f, 1)
        re_, im_ = (f0 + f1) * inv2, (f0 - f1) * inv2 * invj
        for lab, q in ((f"{s}{m}r", re_), (f"{s}{m}i", im_)):
            if q != 0:
                labelled.append((lab, q))
print("labelled parts:", len(labelled), [l for l, _ in labelled], flush=True)
tag = f"scratch/M328B_mus_N{N}_{ROWS}_{tv.replace('/', '_')}_n{nv}_{P}"
calls = [0]


def unit(subset):
    calls[0] += 1
    path = tag + ".ms"
    msolve.write_input(path, [q for _, q in subset], P, pv)
    run = msolve.run_msolve(path, timeout=float(os.environ.get("MS_TIMEOUT", "300")), mode="g2", linalg=2,
                            cores=os.environ.get("CORES", "12-13"), max_rss_gb=2.5, executable="/usr/bin/msolve",
                            require_pass=False)
    if not run.answer.ok:
        print("   NO ANSWER", run.summary()[:200], flush=True)
        return None
    return run.answer.is_unit


t0 = time.time()
full = unit(labelled)
print("full system UNIT:", full, "%.1fs" % (time.time() - t0), flush=True)
if not full:
    print("full system not inconsistent; nothing to minimise")
    sys.exit(0 if full is False else 3)


def key(lab):
    row, m = lab[0], int(lab[1:-1])
    late = row in "RQC"
    return (late, -m if ORD == "hi" else m, row, lab[-1])


cur = list(labelled)
ONLY = os.environ.get("ONLY", "")   # e.g. "MN": try to delete only these rows' parts
for lab in sorted([l for l, _ in labelled if not ONLY or l[0] in ONLY], key=key):
    trial = [(l, q) for l, q in cur if l != lab]
    u = unit(trial)
    if u is None:
        print("   kept (no answer)", lab, flush=True)
        continue
    if u:
        cur = trial
        print("   dropped", lab, flush=True)
    else:
        print("   needed ", lab, flush=True)
print("minimal inconsistent subset (%d parts, %d msolve calls, %.0fs):" % (len(cur), calls[0], time.time() - t0))
print("  ", [l for l, _ in cur])
print("  M,N parts:", [l for l, _ in cur if l[0] in "MNAB"])
print("  degrees:", {l: q.total_degree() for l, q in cur if l[0] in "MNAB"})
