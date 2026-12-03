"""Build a finite invariant-shear obstruction ideal and run safeguarded msolve."""

import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
ROOT = LANE.parents[1]
sys.path.insert(0, str(ROOT))
from qslib import msolve


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case", choices=["fixed", "universal"])
    ap.add_argument("prime", type=int)
    ap.add_argument("--a", default="1")
    ap.add_argument("--d", default="2")
    ap.add_argument("--n", type=int, default=13)
    ap.add_argument("--threads", type=int, default=32)
    ap.add_argument("--timeout", type=int, default=14400)
    ap.add_argument("--memory", type=float, default=340)
    ap.add_argument("--exact", action="store_true")
    ap.add_argument("--build-only", action="store_true")
    args = ap.parse_args()
    scratch = LANE/"scratch"
    scratch.mkdir(exist_ok=True)
    parts = [args.case, str(args.prime), str(args.n)]
    if args.case == "fixed":
        parts.extend(s.replace("/", "_") for s in (args.a, args.d))
    inp = scratch/("shear_"+"_".join(parts)+".in")
    generator = HERE/("higher.py" if args.case == "fixed" else "universal.py")
    cmd = [sys.executable, str(generator), "--prime", str(args.prime), "--n", str(args.n),
           "--msolve-input", str(inp)]
    if args.case == "fixed":
        cmd += ["--a", args.a, "--d", args.d]
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join((str(ROOT), env.get("PYTHONPATH","")))
    ret = subprocess.run(cmd, env=env)
    if ret.returncode:
        print("UNFINISHED: generating the necessary equations failed", flush=True)
        return 3
    sha = hashlib.sha256(inp.read_bytes()).hexdigest()
    print("Guarded input", inp.name, "bytes", inp.stat().st_size, "sha256", sha, flush=True)
    if args.build_only:
        print("BUILD COMPLETE; no elimination requested", flush=True)
        return 0
    out = inp.with_suffix(".exact.out" if args.exact else ".unit.out")
    la = 2 if args.exact else 44
    print("msolve -g 1 -l", la, "-t", args.threads, flush=True)
    run = msolve.run_msolve(inp, out, timeout=args.timeout, threads=args.threads,
                            max_rss_gb=args.memory, linalg=la, mode="g1", verbose=2,
                            log_path=out.with_suffix(".log"))
    print(run.summary(), flush=True)
    if not run.answer.ok:
        print("UNFINISHED: elimination produced no complete answer", flush=True)
        return 3
    if run.answer.is_unit:
        print("UNIT: the stated guarded invariant-shear locus is empty modulo this prime.")
        return 0
    if not args.exact:
        print("UNFINISHED: nonunit output requires the exact -l 2 pass", flush=True)
        return 3
    print("NONUNIT: retained ideal has a complex-algebraic analogue in the stated characteristic.")
    print("weighted quotient dimension", run.answer.vdim(), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
