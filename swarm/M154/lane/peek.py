import sys
from pathlib import Path
sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
from own_engine import load_raw, polarized, make_face, evaluate
raw = load_raw(); pol = polarized(raw); ctx = make_face(N=4)
names = ctx["R"].names()
key = sys.argv[1]
s = evaluate(ctx, raw, pol[key])
k0 = next(i for i, c in enumerate(s.c) if c)
iZ = [names.index(f"Z{k}") for k in range(9)]; ib = names.index("b"); ih = names.index("h")
for i in range(k0, min(k0 + int(sys.argv[2]), 5)):
    print("layer", i - k0, "T-exponent", s.m + i)
    for ex, co in s.c[i].to_dict().items():
        zd = sum(ex[j] for j in iZ)
        if ex[ih] == 0 and zd <= int(sys.argv[3]):
            print("    ", co, " ".join(f"{n}^{e}" for n, e in zip(names, ex) if e))
