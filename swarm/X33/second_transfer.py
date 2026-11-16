"""Extract the generic MHS second-transfer matrix and factor its Q minors.

Run only through swarm/sw run X33, with an external SW_TIMEOUT and log file.
This script is intentionally separate from model.py and never edits it.
All artifacts are under swarm/X33 and individually below 1.8 MB.

Example (to be launched by the root after its current job ends):
  SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X33 \
    swarm/X33/second_transfer.py --time-limit 110 \
    > swarm/X33/runs/second_transfer_Q.txt 2>&1

A gcd equal to W does not exclude higher-codimension degeneracy. The report
only certifies full rank on W!=0 when an individual maximal minor is a
nonzero constant times a power of W (or a nonzero constant).
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import re
import signal
import sys
import time

import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import Model


def write_json(path, data):
    """Split an unusually large JSON record rather than violate lane limits."""
    raw = (json.dumps(data, indent=2) + "\n").encode()
    if len(raw) < 1_750_000:
        path.write_bytes(raw)
    else:
        parts = []
        for start in range(0, len(raw), 1_700_000):
            block = raw[start:start + 1_700_000]
            filename = f"{path.stem}.part{len(parts):04d}.txt"
            (path.parent / filename).write_bytes(block)
            parts.append({"file": filename, "bytes": len(block),
                          "sha256": hashlib.sha256(block).hexdigest()})
        path.write_text(json.dumps({"format": "concatenated JSON chunks",
                                   "parts": parts,
                                   "sha256": hashlib.sha256(raw).hexdigest()}, indent=2) + "\n")
    print("EXPORTED", str(path), flush=True)


def to_sympy(poly, symbols):
    return sp.Poly.from_dict({m: sp.Rational(str(c)) for m, c in poly.to_dict().items()},
                             *symbols, domain=sp.QQ)


def exterior_maximal_minors(matrix, ctx):
    """All n-column minors of an m-by-n matrix, without division."""
    m, n = len(matrix), len(matrix[0])
    states = {(): ctx.constant(1)}
    for column in range(n):
        new = {}
        for subset, coefficient in states.items():
            for row in range(m):
                if row in subset or not matrix[row][column]:
                    continue
                sign = -1 if sum(old > row for old in subset) % 2 else 1
                key = tuple(sorted(subset + (row,)))
                new[key] = new.get(key, ctx.constant(0)) + sign * coefficient * matrix[row][column]
        states = {key: value for key, value in new.items() if value}
        print(json.dumps({"phase": "exterior", "columns": column + 1,
                          "nonzero_minors": len(states),
                          "terms": sum(len(value) for value in states.values())}), flush=True)
    return {rows: states.get(rows, ctx.constant(0)) for rows in itertools.combinations(range(m), n)}


def constant_nullspace(matrix):
    """Intersect coefficient kernels, so the null vectors are truly constant."""
    rows = []
    labels = []
    for i, row in enumerate(matrix):
        dictionaries = [entry.to_dict() for entry in row]
        monomials = sorted(set().union(*(set(entry) for entry in dictionaries)))
        for monomial in monomials:
            rows.append([sp.Rational(str(entry.get(monomial, 0))) for entry in dictionaries])
            labels.append({"matrix_row": i, "monomial": list(map(int,monomial))})
    split = sp.Matrix(rows) if rows else sp.zeros(0, len(matrix[0]))
    return split, labels, split.nullspace()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output-dir", default=str(HERE / "runs"))
    ap.add_argument("--tag", default="second_transfer_Q")
    ap.add_argument("--time-limit", type=int, default=0,
                    help="Optional process alarm; use SW_TIMEOUT as the hard external bound")
    args = ap.parse_args(argv)
    output = Path(args.output_dir).resolve()
    if not output.is_relative_to(HERE):
        raise ValueError("Output directory must be inside swarm/X33")
    if re.fullmatch(r"[A-Za-z0-9_.-]+", args.tag) is None or ".." in args.tag:
        raise ValueError("Unsafe tag")
    output.mkdir(parents=True, exist_ok=True)
    started = time.time()
    phase = "initializing"
    report = {"format": "X33 exact-Q second-transfer analysis v1", "status": "running",
              "scope": "One fixed generic rational second jet. No field or finite-stage existence conclusion."}

    def checkpoint():
        report["phase"] = phase
        report["seconds"] = round(time.time() - started, 3)
        write_json(output / f"{args.tag}.json", report)

    def timed_out(signum, frame):
        raise TimeoutError("Requested internal time limit reached")

    if args.time_limit:
        if args.time_limit < 1:
            raise ValueError("Time limit must be nonnegative")
        signal.signal(signal.SIGALRM, timed_out)
        signal.alarm(args.time_limit)
    try:
        phase = "constructing Z8 polynomial model"
        model = Model(stage=9, prime=0, compact=True, latest=True, gauge=False, span=False)
        model.skip_jet_export = True
        for level in (6, 7):
            model.step(level)
        old_count = len(model.eqs)
        assert old_count == 5, ("unexpected compatibility count through7", old_count)
        model.step(8)
        assert len(model.eqs) == 13, ("unexpected compatibility count through8", len(model.eqs))
        eliminated = {entry["variable"] for entry in model.substitutions}
        variables = [name for name in model.names if name.startswith("k6_") and name not in eliminated]
        assert len(variables) == 7, ("unexpected first-transfer junk", variables)
        indices = [model.names.index(name) for name in variables]
        for equation in model.eqs[:old_count]:
            assert all(not equation.derivative(i) for i in indices), "Old compatibility depends on K6"
        new_equations = model.eqs[old_count:]
        full_matrix = [[equation.derivative(i) for i in indices] for equation in new_equations]
        assert len(full_matrix) == 8 and all(len(row) == 7 for row in full_matrix)
        for row in full_matrix:
            for entry in row:
                assert int(entry.total_degree()) <= 1, "Second-transfer coefficient is not affine"
                assert all(not entry.derivative(i) for i in indices), "K6 dependence is not jointly affine"
                assert all(name.startswith("k3_") for name, degree in zip(model.names, entry.degrees()) if degree > 0), \
                    "Unexpected coefficient dependence beyond the third jet"
        # Use a small polynomial context containing only the actual third-jet
        # parameters in M and W. Projection here is literal variable renaming.
        live = sorted(set(j for entry in [e for row in full_matrix for e in row] + [model.W]
                          if entry for j, degree in enumerate(entry.degrees()) if degree > 0))
        names = [model.names[j] for j in live]
        ctx = fmpq_mpoly_ctx.get(names, ordering="degrevlex")
        def project(entry):
            return ctx.from_dict({tuple(m[j] for j in live): c for m, c in entry.to_dict().items()})
        matrix = [[project(entry) for entry in row] for row in full_matrix]
        W = project(model.W)
        report.update({"model_options": {"stage": 9, "prime": 0, "compact": True,
                                         "latest": True, "gauge": False, "span": False},
                       "stage_statistics": model.stats,
                       "matrix_shape": [8, 7], "columns": variables, "coefficient_variables": names,
                       "matrix_entries_affine_in_third_jet": True,
                       "old_rows_have_zero_derivative": old_count, "W": str(W)})
        write_json(output / f"{args.tag}.matrix.json",
                   {"variables": names, "columns": variables, "matrix": [[str(e) for e in row] for row in matrix],
                    "W": str(W), "equation_indices": list(range(old_count, len(model.eqs))),
                    "definition": "Derivative of the eight new retained stage8 compatibility equations with respect to the seven surviving level6 junk coordinates."})
        del model, full_matrix, new_equations
        phase = "constant nullspace"
        split, labels, kernel = constant_nullspace(matrix)
        report["constant_coefficient_matrix_shape"] = list(split.shape)
        report["constant_kernel_dimension"] = len(kernel)
        report["constant_kernel_basis"] = [[str(value) for value in vector] for vector in kernel]
        write_json(output / f"{args.tag}.nullspace.json",
                   {"coefficient_variables": names, "columns": variables,
                    "split_matrix": [[str(v) for v in row] for row in split.tolist()],
                    "row_labels": labels, "kernel_basis": report["constant_kernel_basis"]})
        if len(kernel) != 1:
            report["status"] = "unexpected constant-kernel dimension; no six-column coverage assertion"
            checkpoint()
            return
        vector = kernel[0]
        for row in matrix:
            assert not sum((ctx.constant(fmpq(str(value))) * entry for value, entry in zip(vector, row)), ctx.constant(0))
        candidates = [j for j, value in enumerate(vector) if value]
        drop = max(candidates, key=lambda j: sum(len(row[j]) for row in matrix))
        keep = [j for j in range(7) if j != drop]
        reduced = [[row[j] for j in keep] for row in matrix]
        report.update({"dropped_column": variables[drop], "kept_columns": [variables[j] for j in keep],
                       "dropped_null_coordinate": str(vector[drop]),
                       "selected_columns_preserve_rank_at_every_parameter_value": True,
                       "rank_upper_bound": 6})
        phase = "division-free maximal minors"
        minors = exterior_maximal_minors(reduced, ctx)
        assert len(minors) == 28
        write_json(output / f"{args.tag}.minors.json",
                   {"variables": names, "kept_columns": report["kept_columns"], "W": str(W),
                    "minors": [{"rows": list(rows), "polynomial": str(poly),
                                "terms": len(poly), "degree": int(poly.total_degree()) if poly else None}
                               for rows, poly in minors.items()]})
        phase = "factoring and gcd"
        symbols = sp.symbols(names)
        Wp = to_sympy(W, symbols)
        gcd = None
        records = []
        certificates = []
        common_guard_order = None
        for rows, poly in minors.items():
            if not poly:
                records.append({"rows": list(rows), "zero": True})
                continue
            qp = to_sympy(poly, symbols)
            gcd = qp.monic() if gcd is None else sp.gcd(gcd, qp).monic()
            content, factors = sp.factor_list(qp)
            reduced_poly, guard_order = qp, 0
            if Wp.total_degree() > 0:
                while True:
                    quotient, remainder = sp.div(reduced_poly, Wp)
                    if not remainder.is_zero:
                        break
                    guard_order += 1
                    reduced_poly = quotient
            common_guard_order = guard_order if common_guard_order is None else min(common_guard_order, guard_order)
            record = {"rows": list(rows), "zero": False, "factor_content": str(content),
                      "factors": [[str(f.as_expr()), int(power)] for f, power in factors],
                      "W_divisibility_order": guard_order,
                      "quotient_after_removing_W": str(reduced_poly.as_expr())}
            if reduced_poly.total_degree() == 0 and not reduced_poly.is_zero:
                certificate = {"rows": list(rows), "identity": "minor = constant * W^power",
                               "constant": str(reduced_poly.as_expr()), "power": guard_order}
                certificates.append(certificate)
                record["pure_W_minor"] = certificate
            records.append(record)
            print(json.dumps({"phase": "factored_minor", "rows": list(rows),
                              "degree": int(qp.total_degree()), "W_order": guard_order,
                              "pure_W": "pure_W_minor" in record}), flush=True)
        report.update({"maximal_minor_count": len(minors),
                       "nonzero_maximal_minor_count": sum(bool(f) for f in minors.values()),
                       "gcd_of_nonzero_minors_monic": str(gcd.as_expr()) if gcd is not None else "0",
                       "common_W_divisibility_order": common_guard_order,
                       "pure_W_minor_certificates": certificates})
        write_json(output / f"{args.tag}.factors.json",
                   {"variables": names, "W": str(W), "minors": records,
                    "gcd_monic": report["gcd_of_nonzero_minors_monic"]})
        if certificates:
            report["rank_six_everywhere_W_nonzero"] = True
            report["interpretation"] = (
                "Exact-Q polynomial minor identity proves rank six for every complex or real third jet with W nonzero. "
                "This is a transfer-rank statement, not existence of compatible stage10 jets."
            )
            report["rank_six_iff_W_nonzero"] = common_guard_order is not None and common_guard_order >= 1
        else:
            report["rank_six_everywhere_W_nonzero"] = None
            report["interpretation"] = (
                "The maximal-minor polynomials and their gcd are exact, but no individual pure-W minor was found. "
                "A gcd result alone does not exclude an extra higher-codimension rank-drop locus."
            )
        report["status"] = "completed exact-Q extraction and factorization"
        phase = "complete"
        checkpoint()
    except TimeoutError as exc:
        report["status"] = "timed out; unfinished phases are not mathematical evidence"
        report["error"] = str(exc)
        checkpoint()
    except Exception as exc:
        report["status"] = "failed; inspect error and saved preceding artifacts"
        report["error"] = repr(exc)
        checkpoint()
        raise
    finally:
        if args.time_limit:
            signal.alarm(0)


if __name__ == "__main__":
    main()
