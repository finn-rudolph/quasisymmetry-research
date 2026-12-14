#!/usr/bin/env bash
# In a shell_job.sbatch allocation, build the pressure project from one commit.
# Cache external packages only. Each attempt has a fresh tree on scratch.
set -euo pipefail
test -n "${SLURM_JOB_ID:-}"
rev=$(git rev-parse --verify "${1:?pressure revision}^{commit}")
base=$HOME/lean/mathlib_base
root=$PWD/../out/ORCH/cold
mkdir -p "$root"
run=$(mktemp -d "$root/run-${SLURM_JOB_ID}.XXXXXXXX")
echo "cold source $rev, tree $(basename "$run")"
git archive "$rev" lean-pressure lean/check.py lean/check.sh | tar -x -C "$run"
cd "$run/lean-pressure"
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS="${SLURM_CPUS_PER_TASK:-4}"
cmp lean-toolchain "$base/lean-toolchain"
python3 - "$base" <<'PY'
import json,sys,pathlib
def deps(root):
    m=json.loads((pathlib.Path(root)/"lake-manifest.json").read_text())
    return {p["name"]:(p["url"],p["rev"]) for p in m["packages"]}
if deps(".") != deps(sys.argv[1]):
    raise SystemExit("Cached dependencies do not match the pinned versions.")
print("External dependencies match", len(deps(".")))
PY
mkdir -p .lake
test ! -e .lake/build
ln -s "$base/.lake/packages" .lake/packages
lean --version
echo "threads $LEAN_NUM_THREADS, virtual memory limit (KiB) $(ulimit -v)"
/usr/bin/time -f 'check wall %e s, user %U s, system %S s, largest process RSS %M KiB' ./check.sh
grep 'Built QS.Lib.PressureInput' .lake/check/build.log || true
echo 'Project-cold check complete. Unfinished proofs are listed above.'
