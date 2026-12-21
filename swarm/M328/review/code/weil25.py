"""M328. The 25 all-pairs system (M297's elimpar '25a': pairs (1,1),(2,2),(3,1),(3,3), growing and opposite, free
amplitudes) as ONE end with complex jets AND complex amplitudes, real profiles (Weil restriction, as weil.py).

usage: weil25.py N rows sign     -> scratch/M328R_weil25_N{N}_{rows}_{sign}.pkl"""
import sys, time
sys.path.insert(0, "swarm/M297/code"); sys.path.insert(0, "swarm/M328/review/code"); sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx
from weil import todict

AM = ["lam", "O", "be", "ga", "al", "alo", "F3", "F3o"]


def build(N, ROWS, sign, verbose=True):
    unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"] + AM
    vars_ = ["j", "T", "n", "h"] + PROF + unk
    R = fmpq_mpoly_ctx.get(vars_)
    G = dict(zip(vars_, R.gens()))
    j, n = G["j"], G["n"]
    z = R.constant(0)
    be, ga, al, alo, F3, F3o = [G[v] for v in ["be", "ga", "al", "alo", "F3", "F3o"]]
    pairs = {"a": (1, [j * n * G["lam"], z, j * n * G["O"]]), "b": (1, [-n * G["lam"], z, n * G["O"]]),
             "c": (2, [j * be, z, z, z, j * ga]), "d": (2, [-be, z, z, z, ga]),
             "a3": (1, [j * al, z, j * alo]), "b3": (1, [-al, z, alo]),
             "c3": (3, [j * F3, z, z, z, z, z, j * F3o]), "d3": (3, [-F3, z, z, z, z, z, F3o])}
    t0 = time.time()
    S, eqs = expand(R, G, N, rows=ROWS, pairs=pairs, verbose=verbose)
    print("expanded %.1fs" % (time.time() - t0), flush=True)
    real = [f"{u}{p}" for u in unk for p in "ri"]
    tv = "T" if sign == "+" else "tau"
    vr = ["j", tv, "n", "h"] + PROF + real
    Rc = fmpq_mpoly_ctx.get(vr)
    Gc = dict(zip(vr, Rc.gens()))
    jj = Gc["j"]
    sub = [Gc[v + "r"] + jj * Gc[v + "i"] if v in unk else (Gc["T"] if sign == "+" else jj * Gc["tau"]) if v == "T"
           else Gc[v] for v in vars_]
    Rf = fmpq_mpoly_ctx.get(vr[1:])
    rel = [jj * jj + 1, Gc["n"] * Gc["h"] - 1]

    def red(f):
        for p in rel:
            f = f % p
        return f

    out = {}
    for s in ["R"] + list(ROWS):
        for m, f in enumerate(eqs[s]):
            if not f:
                continue
            g = red(f.compose(*sub))
            re_, im_ = {}, {}
            for mono, c in g.to_dict().items():
                (im_ if mono[0] == 1 else re_)[tuple(mono[1:])] = c
            for part, dd in (("r", re_), ("i", im_)):
                if dd:
                    out[f"{s}{m}{part}"] = Rf.from_dict(dd)
    return Rf, out


if __name__ == "__main__":
    import pickle
    N, rows, sign = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    t0 = time.time()
    Rf, out = build(N, rows, sign)
    print("built %.1fs" % (time.time() - t0))
    for k in sorted(out, key=lambda l: (int(l[1:-1]), l)):
        if int(k[1:-1]) <= 1:
            print(k, len(out[k]), str(out[k])[:400])
    print({k: len(v) for k, v in out.items()})
    pickle.dump({"vars": list(Rf.names()), "eqs": {k: todict(f) for k, f in out.items()}},
                open(f"scratch/M328R_weil25_N{N}_{rows}_{sign}.pkl", "wb"))
