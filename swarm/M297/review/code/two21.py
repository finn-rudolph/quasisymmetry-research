"""M297. 21's end and its conjugate end (common real profiles), T symbolic: guarded elimination over Q.

usage: two21.py N rows sign   (sign '+' : conj end has T'=T (g>0);  '-' : T'=-T (g<0, T imaginary))"""
import sys, time
sys.path.insert(0, "swarm/M297/review/code")
from local import expand, elim_guarded, PROF
from flint import fmpq_mpoly_ctx

N = int(sys.argv[1]); ROWS = sys.argv[2]; sign = sys.argv[3]
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"]
unkc = [u + "c" for u in unk]
vars_ = ["j", "T", "n", "h"] + PROF + unk + unkc
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
S, eqs = expand(R, G, N, rows=ROWS, verbose=False)
names = R.names()
conj = [G[nm] for nm in names]
conj[names.index("j")] = -G["j"]
if sign == "-":
    conj[names.index("T")] = -G["T"]
for u, c in zip(unk, unkc):
    conj[names.index(u)] = G[c]
order = []
def put(s, m):
    if m < len(eqs[s]) and eqs[s][m]:
        order.append((f"{s}{m}", eqs[s][m]))
        order.append((f"{s}{m}c", S.red(eqs[s][m].compose(*conj))))
put("R", 1)
for m in range(N + 1):
    put("R", m + 1)
    for s in ROWS:
        put(s, m)
PP = ["b02", "c30", "c21", "c12", "I4", "e22", "e04", "e31", "e13", "pp2", "e40", "pp", "b20", "I2", "b11"]
PP = PP if len(sys.argv) <= 4 else sys.argv[4].split(",")


def prefer(lab, p):
    jets = [f"{s}{i}{c}" for i in range(N, 0, -1) for s in "XVU" for c in ("", "c")]
    return (PP + jets) if lab[0] in "MNAB" else (jets + PP)


t0 = time.time()
sol, res, guards = elim_guarded(R, G, order, prefer, S)
print("time %.1fs" % (time.time() - t0))
print("guards:")
for g in guards:
    print("   ", g)
print("residual:", len(res))
import pickle
pickle.dump([(l, str(p)) for l, p in res], open(f"scratch/M297R_two21_N{N}_{ROWS}_{sign}.pkl", "wb"))
for lab, p in res:
    vs = [nm for nm, d in zip(names, p.degrees()) if d]
    print(lab, len(p), vs)
    if len(p) < 3000:
        print("   ", p)
