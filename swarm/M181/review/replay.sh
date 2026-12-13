#!/bin/bash
# Run at the project root. Compare with tracked stdout in the submission.
set -euo pipefail
export SW_MEM_GB=2 SW_CORES=12-15 SW_THREADS=1 SW_ULIMIT=1
d=$(mktemp -d swarm/M181/review/rerun.XXXXXXXX)
trap 'rm -rf "$d"' EXIT
git archive d2b2d24:swarm/M181 | tar -x -C "$d"
for f in rows weights_check second_factor wr_columns slope defect n6 factor_check poly_jets d6_general bilinear_check brief/isodynamic_jets; do
    echo "$f"
    TIMEFORMAT='wall %3R s'
    time swarm/sw run M181 "$d/$f.py" >"$d/$f.out"
    diff -u "$d/$f.txt" "$d/$f.out"
done
echo 'replay complete'
