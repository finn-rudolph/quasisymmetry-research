#!/bin/bash
# Last updated 2026-11-25 08:47 by M91 (Claude Opus 5.5)
# Run the msolve master suite on this node: its master build (~/opt/msolve-master-<cpu>) against its 0.11.0 build
# (~/opt/msolve-0.11.0-<cpu>), and on PASS write the registry line to <outdir>/passes_<cpu>.jsonl (the orchestrator
# appends it to qslib/msolve_passes.jsonl). Refuses (exit 2) on a node of another CPU type than <expected>, so that
# each build is exercised where it is meant to run.
# Usage (inside swarm/ORCH/cluster/shell_job.sbatch, from the root of a checkout that has M91's qslib diff):
#   bash swarm/M91/cluster/suite_job.sh <expected: v3|spr|znver4> <outdir>
# Exit status: the suite's (0 PASS, 1 FAIL, 2 usage or wrong node, 3 a binary cannot run).
set -u
EXP=$1; OUT=$2
mkdir -p "$OUT"
T=$(python -B -c 'from qslib import msolve as M; print(M.cpu_type())')
echo "suite_job: host $(hostname) cpu$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2) type $T (expected $EXP) cores $(nproc) start $(date -Is)"
[ "$T" = "$EXP" ] || { echo "suite_job: WRONG NODE TYPE: $T, expected $EXP (resubmit with --nodelist / --exclude)"; exit 2; }
for b in "$HOME/opt/msolve-0.11.0-$T/bin/msolve" "$HOME/opt/msolve-master-$T/bin/msolve"; do
  echo "suite_job: ${b/#$HOME/\~} sha256 $(sha256sum "$b" | cut -c1-16)"
done
python -B -m qslib.msolve suite --ref "$HOME/opt/msolve-0.11.0-$T/bin/msolve" --test "$HOME/opt/msolve-master-$T/bin/msolve" \
    --record "$OUT/passes_$T.jsonl" --log "$OUT/suite_runs_$T.jsonl"
rc=$?
echo "suite_job: suite rc=$rc end $(date -Is)"
[ ! -s "$OUT/passes_$T.jsonl" ] || { echo "suite_job: registry line:"; cat "$OUT/passes_$T.jsonl"; }
exit $rc
