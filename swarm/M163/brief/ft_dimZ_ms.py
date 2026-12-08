"""M163 brief writer, first test with msolve: is Z, at a random profile, cut by two random hyperplanes empty (mod p)?

Same system as ft_dimZ_red.py (k = 2): the two hyperplanes are v = l_1(t, c, d, a, u), e = l_2(t, c, d, a, u) with
random coefficients, the inverses are ti = z c d, ci = z t d, di = z t c with z t c d = 1. Singular only maps the rows
(no basis); msolve computes the basis over F_p. A unit ideal means: Z has no component of dimension >= 2 at this
profile (CLAIM, mod p, one profile).
Usage: swarm/sw run M163 swarm/M163/brief/ft_dimZ_ms.py <p> <seed> [k]
"""
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from qslib import msolve as MS  # noqa: E402
from qslib import singular as S  # noqa: E402

ATT = ROOT / "swarm/M146/attach/rows"
CONST = "dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
JETS = "r2 r3 r4 r5 r6 s2 s3 s4 s5 s6".split()
CHART = "t ti c ci d di a u v e".split()
OUT = ROOT / "scratch/M163"


def main():
    p, seed = int(sys.argv[1]), int(sys.argv[2])
    k = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    rnd = random.Random(seed)
    vals = {c: rnd.randrange(1, p) for c in CONST}      # same draws as ft_dimZ_red.py with the same seed
    rest = "t c d a u".split()
    lv = "+".join(f"{rnd.randrange(1, p)}*{x}" for x in rest) + f"+{rnd.randrange(1, p)}"
    le = "+".join(f"{rnd.randrange(1, p)}*{x}" for x in rest) + f"+{rnd.randrange(1, p)}"
    keep = rest + (["e"] if k == 1 else []) + ["z"]
    images = {"t": "t", "ti": "z*c*d", "c": "c", "ci": "z*t*d", "d": "d", "di": "z*t*c", "a": "a", "u": "u",
              "v": lv, "e": ("e" if k == 1 else le)}
    allv = CHART + JETS + CONST
    names = "R0_Xi R1_W12 R2_W21 R3_H04 R4_H13 R5_H22 R6_H31 R7_H40".split()
    script = f'''
ring R = {p}, ({",".join(allv)}), dp;
execute(read("{ATT}/field.txt"));
execute(read("{ATT}/rows_chart.txt"));
ring Sx = {p}, ({",".join(keep)}), dp;
map phi = R, {",".join(images[x] for x in CHART)}, {",".join("0" for _ in JETS)}, {",".join(str(vals[c]) for c in CONST)};
''' + "".join(S.emit(f"row{i}", f"phi({n})") for i, n in enumerate(names))
    run = S.run(script, timeout=900, max_rss_gb=1.5, cores="12-15")
    print(f"p={p} seed={seed} k={k} constants={vals}")
    print(f"hyperplanes: v = {lv}" + (f"; e = {le}" if k == 2 else ""))
    if not run.ok:
        print("NOT FINISHED (Singular):", run.reason)
        sys.exit(3)
    polys = [run.values[f"row{i}"].replace(" ", "").replace("\n", "") for i in range(8)]
    polys.append("z*t*c*d-1")
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"dimZ_p{p}_s{seed}_k{k}.ms"
    info = MS.write_input(str(path), polys, p, variables=keep)
    print(f"msolve input {path.relative_to(ROOT)}: {info.n_polys} polynomials in {info.variables}, "
          f"sha256 {info.sha256}")
    res = MS.run_msolve(str(path), timeout=3000, mode="g2", threads=4)
    print(res.summary())
    ans = res.answer
    if not ans.ok:
        print("NO ANSWER:", ans.reason)
        sys.exit(3)
    if ans.is_unit:
        print(f"RESULT: unit ideal: Z cut by {k} random hyperplanes is empty, so dim Z <= {k - 1} at this profile "
              f"(mod {p})")
    else:
        print(f"RESULT: not unit: Z cut by {k} random hyperplanes is nonempty, so dim Z >= {k} at this profile "
              f"(mod {p}); basis of {len(ans.basis)} elements, vdim {ans.vdim()}")


if __name__ == "__main__":
    main()
