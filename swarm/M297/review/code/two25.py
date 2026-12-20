"""M297. 25's end (first pair: growing lam, opposite O) and its conjugate end, T symbolic: guarded elimination.

usage: two25.py N rows sign [Tval]   sign '+' T'=T, '-' T'=-T ; Tval 'sym' or a rational p/q substituted for T."""
import sys, time
sys.path.insert(0, "swarm/M297/review/code")
from local import expand, elim_guarded, PROF
from flint import fmpq_mpoly_ctx, fmpq

N = int(sys.argv[1]); ROWS = sys.argv[2]; sign = sys.argv[3]
Tval = sys.argv[4] if len(sys.argv) > 4 else "sym"
MODE = sys.argv[5] if len(sys.argv) > 5 else "first"
ALL = MODE in ("all", "nofirst")
AMPS = ([] if MODE == "nofirst" else ["lam", "O"]) + (["be", "ga", "al", "alo", "F3", "F3o"] if ALL else [])
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"] + AMPS
unkc = [u + "c" for u in unk]
vars_ = ["j", "T", "n", "h"] + PROF + unk + unkc
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
j, n = G["j"], G["n"]
z = R.constant(0)
pairs = {} if MODE == "nofirst" else {"a": (1, [j * n * G["lam"], z, j * n * G["O"]]), "b": (1, [-n * G["lam"], z, n * G["O"]])}
if ALL:
    be, ga, al, alo, F3, F3o = [G[v] for v in AMPS[-6:]]
    pairs.update({"c": (2, [j * be, z, z, z, j * ga]), "d": (2, [-be, z, z, z, ga]),
                  "a3": (1, [j * al, z, j * alo]), "b3": (1, [-al, z, alo]),
                  "c3": (3, [j * F3, z, z, z, z, z, j * F3o]), "d3": (3, [-F3, z, z, z, z, z, F3o])})
S, eqs = expand(R, G, N, rows=ROWS, pairs=pairs, verbose=False)
names = R.names()
conj = [G[nm] for nm in names]
conj[names.index("j")] = -G["j"]
if sign == "-":
    conj[names.index("T")] = -G["T"]
for u, c in zip(unk, unkc):
    conj[names.index(u)] = G[c]
sub = [G[nm] for nm in names]
if Tval.startswith("j"):
    a, b = map(int, (Tval[1:] or "1/1").split("/"))
    sub[names.index("T")] = G["j"] * fmpq(a, b)
elif Tval != "sym":
    a, b = map(int, Tval.split("/"))
    sub[names.index("T")] = R.constant(fmpq(a, b))
order = []
def put(s, m):
    if m < len(eqs[s]) and eqs[s][m]:
        e1 = S.red(eqs[s][m].compose(*sub))
        e2 = S.red(S.red(eqs[s][m].compose(*conj)).compose(*sub))
        order.append((f"{s}{m}", e1))
        order.append((f"{s}{m}c", e2))
put("R", 1)
for m in range(N + 1):
    put("R", m + 1)
    for s in ROWS:
        put(s, m)
PP = ["b02", "c30", "c21", "c12", "I4", "e22", "e04", "e31", "e13", "pp2", "e40", "pp", "b20", "I2", "b11"]


def prefer(lab, p):
    jets = [f"{s}{i}{c}" for i in range(N, 0, -1) for s in "XVU" for c in ("", "c")]
    amp = [a + c for a in ["O", "lam", "F3", "be", "al", "alo", "ga", "F3o"] if a in AMPS for c in ("", "c")]
    return (PP + amp + jets) if lab[0] in "MNAB" else (jets + amp + PP)


t0 = time.time()
sol, res, guards = elim_guarded(R, G, order, prefer, S, log=lambda s: print(s[:240], flush=True))
print("time %.1fs" % (time.time() - t0))
print("guards:")
for g in guards:
    print("   ", str(g)[:300])
print("residual:", len(res))
import pickle
pickle.dump([(l, str(p)) for l, p in res], open(f"scratch/M297R_two25_N{N}_{ROWS}_{sign}_{Tval.replace('/','_')}{'_' + MODE if MODE != 'first' else ''}.pkl", "wb"))
for lab, p in res:
    vs = [nm for nm, d in zip(names, p.degrees()) if d]
    print(lab, len(p), vs)
    if len(p) < 400:
        print("   ", p)
