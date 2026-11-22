#!/usr/bin/env bash
# M65 prior: LP sign test (realfib_lp.py) on every saved real-box file of the grid run; usage: grid_lp.sh DIR
d=$1
for f in "$d"/m65_fib_*.ms.out; do
  t=$(basename "$f" .ms.out); t=${t#m65_fib_}
  p=$(echo "$t" | sed 's/o/\//g; s/m/-/g; s/_/,/g')
  swarm/sw run M65 swarm/M65/prior/realfib_lp.py "$p" "$f" 2>&1 | grep -v "sign patterns"
done
