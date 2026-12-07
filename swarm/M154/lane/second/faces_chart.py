"""M154 second derivation, step 1: wall faces (lowest T-layer, Z = T z a unit) of the chart equations at h_F = argv[1].
Writes swarm/M154/lane/second/chartfaces_raw_h<h>.txt: name | Nc | Nd | T-exponent | face polynomial in x, l_k, Z_k, profiles
(the face of c^Nc d^Nd * equation; c^Nc d^Nd = (Z0/4)^Nc (-Z0/4)^Nd T^-(Nc+Nd) (1 + O(T)))."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path("swarm/M154/lane/second").resolve()))
from chart_engine import build, evaluate, equations, pstr, G, NAMES, RING, ONE

hval = int(sys.argv[1])
N = int(sys.argv[2]) if len(sys.argv) > 2 else 5
t0 = time.time()
eng, val = build(N)
ih = NAMES.index("h")


def seth(p):
    d = {}
    for ex, co in p.to_dict().items():
        ex2 = list(ex)
        e = ex2[ih]
        ex2[ih] = 0
        if e and hval == 0:
            continue
        d[tuple(ex2)] = d.get(tuple(ex2), 0) + co * hval**e
    return RING.from_dict(d)


out = []
for name, monos in equations().items():
    s, Nc, Nd = evaluate(eng, val, monos)
    cs = [seth(p) for p in s.c]
    k = next((i for i, p in enumerate(cs) if p), None)
    if k is None:
        print(name, "ALL LAYERS VANISH to precision", N, flush=True)
        continue
    used = sorted(n for n, e in zip(NAMES, [max(col) for col in zip(*cs[k].to_dict().keys())]) if e)
    print(f"{name}: terms {len(monos)}, Nc {Nc}, Nd {Nd}, nominal {s.m}, first layer {k} (of {N}), T-exponent {s.m + k}, "
          f"face terms {len(cs[k])}, variables {used}   [{time.time() - t0:.1f} s]", flush=True)
    out.append(f"{name}|{Nc}|{Nd}|{s.m + k}|{pstr(cs[k])}")
Path(f"swarm/M154/lane/second/chartfaces_raw_h{hval}.txt").write_text("\n".join(out) + "\n")
print("time %.1f s" % (time.time() - t0))
