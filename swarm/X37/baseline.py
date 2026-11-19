# Last updated 2026-11-18 22:11 by X37
"""Run M27's ax9_post.py unchanged, routing its exports into this lane."""
import argparse
import json
import runpy
import sys
from pathlib import Path

from qslib.msolve import lint_file, write_input

here = Path(__file__).resolve().parent
args = argparse.ArgumentParser(description=__doc__)
args.add_argument("line", choices=["diag", "g6"])
args.add_argument("--prime", type=int, default=65521)
args.add_argument("--level", type=int, choices=[9,10], default=10)
options = args.parse_args()
sys.path.insert(0, str(here.parent / "M27"))
import m27lib

m27lib.RUNS = str(here / "runs")
tag = f"{options.line}_m27_{options.prime}"


def write_checked(path, names, polys, prime):
    selected = [name for i, name in enumerate(names) if any(f.degrees()[i] for f in polys)]
    path = Path(path)
    # Preserve the generator's declared order for every target, including its auxiliary variables.
    used = polys[0].context().drop_gens([name for name in names if name not in selected])
    compact = [f.project_to_context(used) for f in polys]
    info = write_input(path, compact, prime, selected)
    assert lint_file(path).ok
    if path.stem.endswith(("_base", "_nr2", "_ni2")):
        summary = dict(variables=info.variables, polynomial_count=len(polys),
                       max_degree=max(int(f.total_degree()) for f in polys),
                       max_terms=max(len(f) for f in polys), sha256=info.sha256,
                       bytes=info.nbytes)
        Path(str(path) + ".meta.json").write_text(json.dumps(summary, indent=1) + "\n")
    return selected


m27lib.write_msolve = write_checked
sys.argv = ["ax9_post.py", "--L", str(options.level), "--p", str(options.prime),
            "--g0", "*-8" if options.line == "diag" else "6", "--tag", tag]
runpy.run_path(str(here.parent / "M27" / "ax9_post.py"), run_name="__main__")
