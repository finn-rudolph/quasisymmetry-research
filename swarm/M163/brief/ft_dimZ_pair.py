"""M163 brief writer, first test, coordinate-pair slices: dim Z <= 1 at a random profile, mod p.

A component of Z of dimension >= 2 has two chart coordinates that are algebraically independent on it, so it meets
{x = x0, y = y0} for random x0, y0. On Z, eta is integral over C[t^+-1, c^+-1, d^+-1, a, u, v] (R_0 is quadratic in
eta with unit leading coefficient -16 c d t^2), so the two coordinates can be taken among t, c, d, a, u, v. Hence:
dim Z <= 1 at this profile iff, for each of the 15 pairs (x, y) from t, c, d, a, u, v, Z cut by {x = x0, y = y0}
(random values) is empty (with probability 1 over the values; mod p a CLAIM).
This script does one pair: Singular over F_p, constants and the pair replaced by random residues, the remaining
coordinates kept, with an inverse variable and the relation x xi - 1 for each of t, c, d that is kept.
Usage: swarm/sw run M163 swarm/M163/brief/ft_dimZ_pair.py <p> <seed> <x> <y>
"""
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib import singular as S  # noqa: E402

ATT = ROOT / "swarm/M146/attach/rows"
CONST = "dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
JETS = "r2 r3 r4 r5 r6 s2 s3 s4 s5 s6".split()
CHART = "t ti c ci d di a u v e".split()


def main():
    p, seed, x, y = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    rnd = random.Random(seed)
    vals = {c: rnd.randrange(1, p) for c in CONST}
    coords = "t c d a u v e".split()
    assert x in coords and y in coords and x != y
    fixed = {x: rnd.randrange(1, p), y: rnd.randrange(1, p)}
    keep = []
    images = {}
    for cc in coords:
        if cc in fixed:
            images[cc] = str(fixed[cc])
            if cc in "tcd":
                images[cc + "i"] = str(pow(fixed[cc], p - 2, p))
        else:
            keep.append(cc)
            images[cc] = cc
            if cc in "tcd":
                keep.append(cc + "i")
                images[cc + "i"] = cc + "i"
    tor = [f"{cc}*{cc}i-1" for cc in "tcd" if cc not in fixed]
    lin = [f"{x} = {fixed[x]}", f"{y} = {fixed[y]}"]
    k = 2
    allv = CHART + JETS + CONST
    script = f'''
ring R = {p}, ({",".join(allv)}), dp;
execute(read("{ATT}/field.txt"));
execute(read("{ATT}/rows_chart.txt"));
ring Sx = {p}, ({",".join(keep)}), dp;
map phi = R, {",".join(images[cc] for cc in CHART)}, {",".join("0" for _ in JETS)}, {",".join(str(vals[c]) for c in CONST)};
ideal rows = phi(R0_Xi), phi(R1_W12), phi(R2_W21), phi(R3_H04), phi(R4_H13), phi(R5_H22), phi(R6_H31), phi(R7_H40);
ideal I = rows, {", ".join(tor) if tor else "0"};
int tt = timer;
option(redSB);
ideal G = std(I);
{S.emit("dim", "dim(G)")}
{S.emit("unit", "(size(G) == 1 && deg(G[1]) == 0)")}
{S.emit("ngens", "size(G)")}
{S.emit("seconds", "timer - tt")}
'''
    run = S.run(script, timeout=int(sys.argv[5]) if len(sys.argv) > 5 else 900, max_rss_gb=1.8, cores="12-15")
    print(f"p={p} seed={seed} k={k} constants={vals}")
    print(f"slice: {lin}")
    if not run.ok:
        print("NOT FINISHED:", run.reason)
        sys.exit(3)
    v = run.values
    print(f"pair ({x}, {y}): dim(Z cut) = {v['dim']}  unit ideal = {v['unit']}  "
          f"basis size = {v['ngens']}  ({v['seconds']} s)")


if __name__ == "__main__":
    main()
