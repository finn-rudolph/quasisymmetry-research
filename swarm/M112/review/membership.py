"""M112: which parameter points lie in the experiment's Zariski-open sets (PROOF.md Sec. 5)?

Given the parameter-field upper bound rank A_O <= |O| - nu (generic.py / parameter_rank.c, the experiment's
computation), a point lies in the open set iff b != 0, the parameter factors are nonzero, and rank A(point) >= n - nu,
which a rank mod 32003 shows (rank over Q >= rank mod p). This rebuilds the experiment's parameter matrix A (its own
code, copy in swarm/M112/astra/), evaluates it at each point mod 32003 and computes the nullity (rank_check --kernel;
membership iff nullity == nu of the test point). Points are given in the experiment's rescaled coordinates:
(i): (alpha, gamma, rho) = (a/b, g/b, b^2); (ii-a): (rho, gamma) = (b^2, g/b), with b = -h0, g = g0/2, a = -2 s0.

Usage: swarm/sw run M112 swarm/M112/review/membership.py {i|ii-a} "x,y[,z]" ...
"""
import sys
from fractions import Fraction
from math import prod
from pathlib import Path
from subprocess import run

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "astra"))
import generic  # noqa: E402  (the experiment's code, copy)
import verify  # noqa: E402

PRIME = 32003


def value(poly, point):
    return sum(c.numerator * pow(c.denominator, -1, PRIME) * prod(pow(v % PRIME, j, PRIME) for v, j in zip(point, e))
               for e, c in poly.items()) % PRIME


def main():
    case = sys.argv[1]
    point_polys, variables = verify.point_polynomials(case)
    mult = verify.choose_multipliers(point_polys, variables, case)
    system, params, variables = generic.coefficient_system(case)
    rows, coeffs, index = generic.coefficient_matrix(system, mult)
    target_names = ["1"] if case == "i" else ["r2", "t2j1"]
    targets = [index[tuple(int(t == v) for v in variables)] for t in target_names]
    test = [3, 5, 7] if case == "i" else [7, 5]
    with verify.rank_executable() as exe:
        results = []
        for text in [",".join(map(str, test))] + sys.argv[2:]:
            pt = [Fraction(s) for s in text.split(",")]
            ptp = [x.numerator * pow(x.denominator, -1, PRIME) % PRIME for x in pt]
            vals = [value(c, ptp) for c in coeffs]
            data = [f"{len(rows)} {len(index)} {sum(map(len, rows))} {len(targets)}", " ".join(map(str, targets))]
            for i, row in enumerate(rows):
                data.extend(f"{i} {j} {vals[c]}" for j, c in row.items())
            r = run([str(exe), "--kernel"], input="\n".join(data), text=True, capture_output=True)
            if r.returncode == 0:
                nullity = int(r.stdout.split()[0])
            else:
                nullity = None  # rank_check exits 1 when a target column lies in the kernel support
            results.append((text, nullity))
    nu = results[0][1]
    print(f"{case}: params {params}; n = {len(index)}; test point {results[0][0]}: nullity {nu}")
    for text, nullity in results[1:]:
        inside = nullity == nu
        print(f"  point ({text}): nullity mod {PRIME} = {nullity}: {'in the open set' if inside else 'NOT shown'}")


if __name__ == "__main__":
    main()
