#!/usr/bin/env bash
# Coordinate-pair slices of Z at one random profile (ft_dimZ_pair.py), sequentially; transcript on stdout.
# Pairs among t, c, d, a, u, v suffice: on Z, eta is integral over C[t^+-1, c^+-1, d^+-1, a, u, v] (R_0 is quadratic
# in eta with the unit leading coefficient -16 c d t^2), so a transcendence basis of a component can be chosen there.
# Usage: swarm/M163/brief/ft_pairs.sh <p> <seed> [pairs, e.g. "t c" "t d"]   (from the repository root)
p=$1; seed=$2; shift 2
if [ $# -eq 0 ]; then
  set -- "t c" "t d" "c d" "t a" "t u" "t v" "c a" "c u" "c v" "d a" "d u" "d v" "a u" "a v" "u v"
fi
for pair in "$@"; do
  SW_TIMEOUT=700 SW_MEM_GB=2 swarm/sw run M163 swarm/M163/brief/ft_dimZ_pair.py "$p" "$seed" $pair 600 2>&1 \
    | grep -E "^pair|NOT FINISHED|killed|Error|error" || echo "pair ($pair): no output"
done
echo "ft_pairs done"
