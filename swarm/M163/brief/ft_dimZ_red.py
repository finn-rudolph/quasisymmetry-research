"""M163 brief writer, first test, reduced form (6 variables): the dimension of Z = V(R_0..R_7) in the chart U at a random profile, mod p.

Question: at a random point of the 14-dimensional constant space (delta, the seven lower constants, h_FFF and the
five level-5 constants), does Z itself already have dimension <= 1?  If so, (T) holds at that profile for a trivial
reason (an S of (T) lies in Z), and the whole content of (T) sits on the proper subvariety of profiles where the
dimension of Z jumps.

Method: Singular over F_p, constants replaced by random residues. The k random affine hyperplanes are written as
v = l_1(t, c, d, a, u) and (k = 2) e = l_2(t, c, d, a, u) with random coefficients (a generic pair of hyperplanes has
this form), substituted; the inverses become ti = z c d, ci = z t d, di = z t c with z t c d = 1. So Z cut by the
hyperplanes is V(substituted rows, z t c d - 1) in the variables of the remaining coordinates and z.  Cut with k
random affine hyperplanes:
k = 2 unit ideal  <=>  dim Z <= 1 (a variety of dim >= 2 meets two generic hyperplanes);
k = 1 not unit    <=>  dim Z >= 1.  Also the plain dimension of Z (k = 0), if it finishes.
Evidence level: CLAIM (mod p, one random profile per prime).
Usage: swarm/sw run M163 swarm/M163/brief/ft_dimZ_red.py <p> <seed> <k>   (k = 1 or 2)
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
    p, seed, k = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rnd = random.Random(seed)
    vals = {c: rnd.randrange(1, p) for c in CONST}
    assert k in (1, 2)
    rest = "t c d a u".split()
    lv = "+".join(f"{rnd.randrange(1, p)}*{x}" for x in rest) + f"+{rnd.randrange(1, p)}"
    le = "+".join(f"{rnd.randrange(1, p)}*{x}" for x in rest) + f"+{rnd.randrange(1, p)}"
    keep = rest + (["e"] if k == 1 else []) + ["z"]
    allv = CHART + JETS + CONST
    images = {"t": "t", "ti": "z*c*d", "c": "c", "ci": "z*t*d", "d": "d", "di": "z*t*c", "a": "a", "u": "u",
              "v": lv, "e": ("e" if k == 1 else le)}
    lin = [f"v = {lv}"] + ([f"e = {le}"] if k == 2 else [])
    script = f'''
ring R = {p}, ({",".join(allv)}), dp;
execute(read("{ATT}/field.txt"));
execute(read("{ATT}/rows_chart.txt"));
ring Sx = {p}, ({",".join(keep)}), dp;
map phi = R, {",".join(images[x] for x in CHART)}, {",".join("0" for _ in JETS)}, {",".join(str(vals[c]) for c in CONST)};
ideal rows = phi(R0_Xi), phi(R1_W12), phi(R2_W21), phi(R3_H04), phi(R4_H13), phi(R5_H22), phi(R6_H31), phi(R7_H40);
ideal I = rows, z*t*c*d-1;
int tt = timer;
option(redSB);
ideal G = std(I);
{S.emit("dim", "dim(G)")}
{S.emit("unit", "(size(G) == 1 && deg(G[1]) == 0)")}
{S.emit("ngens", "size(G)")}
{S.emit("seconds", "timer - tt")}
'''
    run = S.run(script, timeout=3300, max_rss_gb=1.8, cores="12-15")
    print(f"p={p} seed={seed} k={k} constants={vals}")
    print(f"hyperplanes={lin}")
    if not run.ok:
        print("NOT FINISHED:", run.reason)
        sys.exit(3)
    v = run.values
    # z t c d = 1 identifies V(...) with the cut of Z in U, so Singular's dim is the dimension of that cut.
    print(f"dim(Z cut by {k} hyperplanes) = {v['dim']}  unit ideal = {v['unit']}  "
          f"basis size = {v['ngens']}  ({v['seconds']} s)")


if __name__ == "__main__":
    main()
