#!/usr/bin/env bash
# M119's own stage-9/10 residuals at a rational point (alg_jets.py, sample elimination), written to $2.
# usage, inside a copy of swarm/M119/lane/: m119_residuals.sh "h g s" OUTFILE
set -eu
read -r h g s <<< "$1"
rm -f "$2"
${PY:-python3} -B alg_jets.py 10 --h "$h" --g "$g" --s "$s" --gb --manual --save-remainders "$2" | Singular -q > /dev/null
wc -l "$2"
