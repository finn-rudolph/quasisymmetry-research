#!/usr/bin/env bash
# M299 referee: rerun the lane's evidence scripts with default arguments and diff against the committed outputs.
cd "$(dirname "$0")/../../.."
for f in lowest algebraic q2form genpole3 genpole_mixed_m check_pole_modp m126_pole genpole_y0c check_genpole_modp check_alpha_modp genpole_zero_m genpole_xreg_m check_mixed_modp; do
  s=$(date +%s)
  SW_TIMEOUT=900 swarm/sw run M299 swarm/M299/$f.py > swarm/M299/review/rerun/$f.txt 2>&1
  st=$?
  e=$(date +%s)
  # strip timings "(1.7 s)" before diffing
  if diff <(sed -E 's/\(?[0-9]+\.[0-9]+ ?s\)?//g' swarm/M299/$f.txt) <(sed -E 's/\(?[0-9]+\.[0-9]+ ?s\)?//g' swarm/M299/review/rerun/$f.txt) > /dev/null; then same=identical; else same=DIFFERENT; fi
  echo "$f: exit $st, $((e-s)) s, $same"
done
