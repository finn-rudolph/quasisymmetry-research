import os, sys
sys.argv = [sys.argv[0]] + sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import random
import flow_q as FQ
rows = [FQ.RJ.load(sys.argv[1], i) for i in range(24)]
rng = random.Random(5)
q = lambda: rng.randint(2, FQ.P - 2)
pos = (q(), q(), q())
for name in ("hF", "omG"):
    prof = [0] * 13
    prof[FQ.RJ.PROF.index(name)] = q()
    prof[FQ.RJ.PROF.index("omF")] = 4   # g = 0 so that order 3 is not a point move
    FQ.run(rows, pos, prof, f"only {name} (and omF = 4)")
for move in (False, True):
    FQ.MOVE = move
    prof = [0] * 13; prof[FQ.RJ.PROF.index("omF")] = 4
    FQ.run(rows, pos, prof, f"all constants 0 except omF = 4 (g = k = 0), move={move}")
# 5-jet dims at q: state limit vs the full rows at z = 1 (the actual position), I, +h, +h^2, +h^3
for label, prof in (("g = k = 0", None), ("random", "rnd"), ("zero", "zero")):
    if prof is None:
        prof = [q() for _ in range(13)]; prof[FQ.RJ.PROF.index("omF")] = 4
        prof[FQ.RJ.PROF.index("lFG")] = (-2 * prof[FQ.RJ.PROF.index("omG")]) % FQ.P
    elif prof == "rnd":
        prof = [q() for _ in range(13)]
    else:
        prof = [0] * 13
    L = [FQ.local_q(i, R, pos, prof) for i, R in enumerate(rows)]
    P0 = [l.get(0, {}) for l in L]
    full = []
    for l in L:
        f = {}
        for g in l.values():
            for m, x in g.items():
                f[m] = (f.get(m, 0) + x) % FQ.P
        full.append({m: x for m, x in f.items() if x})
    const = sum(1 for f in full if (0, 0, 0, 0) in f)
    print(f"[{label}] q, n = 5: dims state limit {FQ.RJ.jets(P0)[0]}; full rows at the position "
          f"{FQ.RJ.jets(full)[0] if not const else 'unit ideal (' + str(const) + ' rows nonzero at q)'}", flush=True)
