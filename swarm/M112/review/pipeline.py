"""M112: the experiment's certificate pipelines up to, and without, their rational and symbolic rank computations.

Uses the copies in swarm/M112/astra/ (verify.py, generic.py, rank_check.c). For each certificate it rebuilds the
matrix A exactly as the experiment's code does, runs rank_check.c in its --kernel mode only (nullspace mod 32003;
the rational rank of A_O is not computed), and reports rows, columns n, nullity nu, |O| and whether the target
columns lie outside O (rank_check exits 1 otherwise). For the parameter-field certificates it also writes the input
that generic.py would send to parameter_rank.c (scratch file, sha256 printed), without running parameter_rank.

Usage: swarm/sw run M112 swarm/M112/review/pipeline.py {point-i|point-ii-a|generic-i|generic-ii-a} [outdir]
"""
import hashlib
import math
import sys
import time
from pathlib import Path
from subprocess import run

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "astra"))
import generic  # noqa: E402  (the experiment's code, copy)
import verify  # noqa: E402


def kernel_only(rows_text, exe):
    t0 = time.time()
    r = run([str(exe), "--kernel"], input=rows_text, text=True, capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"rank_check --kernel exited {r.returncode} (1: a target column lies in O, or bad input)")
    dim, *indices = map(int, r.stdout.split())
    return dim, indices, time.time() - t0


def point(case):
    """verify.rational_matrix, with rank_check in --kernel mode."""
    polys, variables = verify.point_polynomials(case)
    target_names = ["1"] if case == "i" else ["r2", "t2j1"]
    multipliers = verify.choose_multipliers(polys, variables, case)
    equations = []
    for f in polys:
        coeffs = verify.parse_polynomial(f, variables)
        denominator = math.lcm(*(c.denominator for c in coeffs.values()))
        equations.append({m: int(c * denominator) for m, c in coeffs.items() if c})
    rows, monomials = [], set()
    for f, h in zip(equations, multipliers):
        for m, coefficient in h.items():
            if not coefficient:
                continue
            row = {tuple(x + y for x, y in zip(m, e)): v for e, v in f.items()}
            rows.append(row)
            monomials.update(row)
    index = {m: i for i, m in enumerate(sorted(monomials))}
    targets = [index[tuple(int(v == t) for v in variables)] for t in target_names]
    data = [f"{len(rows)} {len(index)} {sum(map(len, rows))} {len(targets)}", " ".join(map(str, targets))]
    for i, row in enumerate(rows):
        data.extend(f"{i} {index[m]} {c}" for m, c in row.items())
    text = "\n".join(data)
    with verify.rank_executable() as exe:
        nullity, O, sec = kernel_only(text, exe)
    print(f"point {case}: {len(polys)} polynomials in {variables}; rows {len(rows)}, columns {len(index)}, "
          f"nullity mod 32003 {nullity}, |O| {len(O)}, targets {target_names} outside O; "
          f"|O| - nu = {len(O) - nullity} (the rational rank of A_O the experiment reports must equal this); "
          f"kernel {sec:.1f} s; input sha256 {hashlib.sha256(text.encode()).hexdigest()[:16]}", flush=True)


def parameter_field(case, outdir):
    """generic.check, without rank_upper's run of parameter_rank.c."""
    t0 = time.time()
    point_polys, variables = verify.point_polynomials(case)
    mult = verify.choose_multipliers(point_polys, variables, case)
    system, params, variables = generic.coefficient_system(case)
    point = [3, 5, 7] if case == "i" else [7, 5]
    rows, coeffs, index = generic.coefficient_matrix(system, mult)
    values = [generic.sample_value(c, point) for c in coeffs]
    target_names = ["1"] if case == "i" else ["r2", "t2j1"]
    targets = [index[tuple(int(t == v) for v in variables)] for t in target_names]
    with verify.rank_executable() as exe:
        data = [f"{len(rows)} {len(index)} {sum(map(len, rows))} {len(targets)}", " ".join(map(str, targets))]
        for i, row in enumerate(rows):
            data.extend(f"{i} {j} {values[c]}" for j, c in row.items())
        nullity, O, sec = kernel_only("\n".join(data), exe)
    outside = generic.restrict_columns(rows, O)
    schedule = generic.stored_schedule() if case == "i" else generic.pivot_schedule(outside, values)
    # the input rank_upper would send to parameter_rank.c (copied from generic.rank_upper)
    used = sorted({c for row in outside for c in row.values()})
    label = {c: i for i, c in enumerate(used)}
    ncols = 1 + max(j for row in outside for j in row)
    denominator = math.lcm(*(v.denominator for i in used for v in coeffs[i].values()))
    lines = [f"{len(outside)} {ncols} {len(used)} {len(params)} {len(schedule)}"]
    for i in used:
        lines.append("+".join(str(int(c * denominator)) + "".join(f"*{v}^{k}" for v, k in zip("ABC", e) if k)
                              for e, c in coeffs[i].items()).replace("+-", "-"))
    for row in outside:
        lines.append(str(len(row)) + " " + " ".join(f"{j} {label[c]}" for j, c in row.items()))
    lines.extend(f"{i} {j}" for i, j in schedule)
    text = "\n".join(lines)
    out = Path(outdir) / f"parameter_rank_input_{case}.txt"
    out.write_text(text)
    print(f"parameter field {case}: params {params}, test point {point}; {len(system)} polynomials in {variables}; "
          f"rows {len(rows)}, columns {len(index)}, nullity mod 32003 at the test point {nullity}, |O| {len(O)}, "
          f"targets {target_names} outside O; A_O: {len(outside)} nonzero rows, {ncols} columns; schedule "
          f"{len(schedule)} = |O| - nu: {len(schedule) == len(O) - nullity}; parameter_rank input {out} "
          f"sha256 {hashlib.sha256(text.encode()).hexdigest()}; {time.time() - t0:.0f} s (kernel {sec:.1f} s)",
          flush=True)


if __name__ == "__main__":
    what = sys.argv[1]
    outdir = sys.argv[2] if len(sys.argv) > 2 else str(HERE.parent / "scratch")
    if what.startswith("point-"):
        point(what[len("point-"):])
    else:
        parameter_field(what[len("generic-"):], outdir)
