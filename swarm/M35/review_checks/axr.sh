#!/usr/bin/env bash
# usage: axr.sh <tag> <msolve timeout> -- ax1 args ; generator under ulimit -v 3 GB, cores 16-19, 900 s
S=swarm/M35/review_checks
tag=$1; to=$2; shift 2; [ "$1" = "--" ] && shift
cd $S/repo
t0=$(date +%s)
( ulimit -v 3000000; PYTHONPATH=swarm/M35 timeout 900 taskset -c 16-19 .venv/bin/python swarm/M35/ax1.py --tag "$tag" "$@" 2>&1 ) | grep -v written
echo "   [generator $(( $(date +%s) - t0 )) s]"
for f in swarm/M35/runs/${tag}_*.ms; do
  [ -f "$f" ] || continue
  $S/msw.sh "$f" "$to" -g 2
done
