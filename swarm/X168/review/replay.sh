#!/bin/bash
# From the project root. Copy each script, run serially, compare complete stdout and stderr.
set -eu
export PYTHONPATH=.venv/lib/python3.12/site-packages SW_MEM_GB=2 SW_THREADS=1 SW_TIMEOUT=180
lane=swarm/X168
workdir=$(mktemp -d "$lane/review/run.XXXXXX")
trap 'rm -f "$workdir"/*.py "$workdir"/*.txt; rmdir "$workdir"' EXIT
sha256sum --check "$lane/checks/SHA256SUMS.txt"
for check in kernel trace cubic symbols turning radial cylinder strain_test vertical_test; do
    base=checks
    if [[ "$check" = *_test ]]; then base=brief; fi
    cp "$lane/$base/$check.py" "$workdir/"
    echo "$check"
    TIMEFORMAT='Wall %3R s'
    time swarm/sw run X168 "$workdir/$check.py" > "$workdir/$check.txt" 2>&1 || { cat "$workdir/$check.txt"; exit 3; }
    cmp "$lane/$base/$check.txt" "$workdir/$check.txt"
    echo 'Exact match'
done
