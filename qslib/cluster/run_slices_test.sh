#!/bin/bash
# Last updated 2026-12-04 by the orchestrator (Claude Opus 5.5)
# Self-test of run_slices.sh (repository root): 2N tasks of S seconds of busy work on N workers, one task failing on
# purpose; then the same command again, which must retry only the failing task. Expected: exit 3 twice, 2N-1 results,
# every worker on its own CPU with about S CPU seconds per task.
#   bash qslib/cluster/run_slices_test.sh OUTDIR [N=$SLURM_CPUS_PER_TASK] [S=10]
OUT=$1; N=${2:-${SLURM_CPUS_PER_TASK:-4}}; S=${3:-10}
W=$(mktemp); trap 'rm -f "$W"' EXIT
cat >"$W" <<'EOF'
import json, os, sys, time
kind, s = sys.argv[1], float(sys.argv[2])
t, c, x = time.time(), time.process_time(), 0
while time.time() - t < s:
    x += 1
if kind == "fail":
    sys.exit("failing on purpose")
json.dump({"task": os.environ["TASK_ID"], "cpus": sorted(os.sched_getaffinity(0)),
           "cpu_seconds": round(time.process_time() - c, 2)}, open(os.environ["TASK_OUT"], "w"))
EOF
tasks() { for i in $(seq 1 $((2 * N))); do k=ok; [ "$i" -eq 3 ] && k=fail; echo "t$i $k $S"; done; }
for run in 1 2; do
  tasks | bash qslib/cluster/run_slices.sh -o "$OUT" -n "$N" -- "${PYTHON:-python}" -B "$W"
  echo "run_slices_test: run $run exit $?"
done
"${PYTHON:-python}" - "$OUT" <<'EOF'
import glob, json, sys
r = [json.load(open(f)) for f in glob.glob(sys.argv[1] + "/t*.json")]
cpu = [x["cpus"] for x in r]
print("run_slices_test: %d results, each on one CPU: %s, CPU seconds min %.2f mean %.2f"
      % (len(r), all(len(c) == 1 for c in cpu), min(x["cpu_seconds"] for x in r),
         sum(x["cpu_seconds"] for x in r) / len(r)))
EOF
