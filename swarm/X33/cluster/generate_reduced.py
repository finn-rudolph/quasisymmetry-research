"""Generate and export one of X33's two complementary reduced MHS branches.

No network, installation, or solver invocation. On the workstation invoke
only through swarm/sw run X33; on the cluster use its prepared Python.
Requires python-flint and numpy and a clean checkout of branch swarm.
All writes remain under swarm/X33, with individual artifacts below 1.8 MB.
"""
from __future__ import annotations

import argparse
import gc
import json
from pathlib import Path
import re
import sys
import time

LANE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LANE))
from localized_model import main as localized_main
from export_solver import main as export_main


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--branch", choices=("generic", "nonzero", "zero"), default="generic")
    ap.add_argument("--prime", type=int, default=32003)
    ap.add_argument("--stage", type=int, default=10)
    ap.add_argument("--tag")
    ap.add_argument("--sections", default="0", help="Comma-separated numbers of random affine sections; zero is unsectioned")
    ap.add_argument("--seed", type=int, default=330033)
    ap.add_argument("--order", choices=("high-first", "low-first", "source"), default="high-first")
    ap.add_argument("--output-dir", default=str(LANE / "cluster" / "generated_reduced"))
    ap.add_argument("--no-compress", action="store_true",
                    help="Diagnostic option; default compression is normally preferable")
    args = ap.parse_args(argv)
    if not 8 <= args.stage <= 10:
        raise ValueError("Reduced generator supports stages8..10 only")
    branch = "zero" if args.branch == "zero" else "generic"
    implementation_branch = "zero" if branch == "zero" else "nonzero"
    tag = args.tag or f"reduced_{branch}_p{args.prime}"
    if re.fullmatch(r"[A-Za-z0-9_.-]+", tag) is None or ".." in tag:
        raise ValueError("Unsafe output tag")
    output = Path(args.output_dir).resolve()
    if not output.is_relative_to(LANE):
        raise ValueError("Output directory must be below swarm/X33")
    sections = [int(part) for part in args.sections.split(",") if part.strip()]
    if not sections or any(n < 0 for n in sections) or len(set(sections)) != len(sections):
        raise ValueError("Provide distinct nonnegative section counts")
    started = time.time()
    generation_args = ["--branch", implementation_branch, "--prime", str(args.prime),
                       "--stage", str(args.stage), "--tag", tag]
    if args.no_compress:
        generation_args.append("--no-compress")
    status = localized_main(generation_args)
    if status != 0:
        raise RuntimeError("Reduced generation stopped at an uncertified pivot; partial models were not exported to a solver")
    # localized_main's model is now out of scope. Release Python containers
    # before interpreting expanded solver equations in a fresh FLINT context.
    gc.collect()
    source = LANE / "runs" / f"{tag}_L{args.stage}.json"
    data = json.loads(source.read_text())
    if (data.get("branch") != branch or data.get("prime") != args.prime or
            data.get("stage") != args.stage or
            data.get("localization", {}).get("phase") != f"completed stage{args.stage}"):
        raise AssertionError("Final model metadata does not match the completed request")
    steps = data["localization"]["steps"]
    if [record["stage"] for record in steps] != list(range(8, args.stage + 1)):
        raise AssertionError("Missing second-transfer elimination certificate")
    rank = 6 if branch == "generic" else 5
    for record in steps:
        if not (record["rank"] == rank and record["adjugate_identity_verified"]
                and record["selected_equations_verified"]):
            raise AssertionError("Unverified affine elimination")
        if branch == "zero" and record["unit"]["ell_power"] != 0:
            raise AssertionError("Zero-branch elimination inverted a nonconstant")
    if branch == "generic" and data["localization"]["guard"] != "ell*ivell-1=0":
        raise AssertionError("Missing explicit generic-branch guard")
    # These are presentation bounds, not dimensions or independence claims.
    if args.stage == 10:
        pressure = data.get('pressure_fourth_elimination') or {}
        if pressure.get('performed'):
            if not pressure.get('selected_equation_verified'):
                raise AssertionError('Unverified pressure elimination')
            variable_bound, equation_bound = (24, 26) if branch == 'generic' else (25, 29)
        else:
            variable_bound, equation_bound = (25, 27) if branch == "generic" else (26, 30)
        if data["physical_variable_count"] > variable_bound:
            raise AssertionError("Unexpected extra physical coordinate after reduction")
        if data["localized_equation_count_without_inverse_guard"] > equation_bound:
            raise AssertionError("Unexpected extra compatibility equation after reduction")
    reports = []
    for number in sections:
        export_tag = tag if number == 0 else f"{tag}_section{number}_seed{args.seed}"
        export_main([str(source), "--tag", export_tag, "--sections", str(number),
                     "--seed", str(args.seed), "--order", args.order,
                     "--output-dir", str(output)])
        report = output / f"{export_tag}.solver.json"
        reports.append(str(report.relative_to(LANE)))
    package = {"format": "X33 reduced branch cluster package v1",
               "branch": branch, "prime": args.prime, "stage": args.stage,
               "source_manifest": str(source.relative_to(LANE)),
               "branch_scope": data["branch_scope"],
               "physical_variable_count": data["physical_variable_count"],
               "compatibility_equations_without_inverse_guard": data["localized_equation_count_without_inverse_guard"],
               "second_transfer_certificates": steps,
               "pressure_fourth_elimination": data.get('pressure_fourth_elimination'),
               "solver_manifests": reports,
               "scope": "One complementary branch over the fixed generic second jet. The other branch is needed for a full-slice exclusion. Finite jets only.",
               "seconds": round(time.time() - started, 3)}
    package_path = output / f"{tag}.package.json"
    raw = json.dumps(package, indent=2) + "\n"
    if len(raw.encode()) >= 1_800_000:
        raise ValueError("Package report exceeds lane file limit")
    package_path.write_text(raw)
    print("EXPORTED", str(package_path), flush=True)
    print("REDUCED_GENERATION_DONE", json.dumps({"branch": branch, "prime": args.prime,
                                               "stage": args.stage, "seconds": package["seconds"]}), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
