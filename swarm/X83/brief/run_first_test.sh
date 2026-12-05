#!/bin/bash
# Brief writer X83 (second): the first test on the varying-centre square-root wall, reproduced (about 2 min).
# From the repository root: bash swarm/X83/brief/run_first_test.sh
# vwall_faces.py (the 13 faces with X free; the first brief writer's script, unchanged) writes vwall_faces.txt.
set -u
cd "$(git rev-parse --show-toplevel)"
B=swarm/X83/brief
run() { SW_CORES=${SW_CORES:-0-7} SW_TIMEOUT=900 swarm/sw run X83 "$@"; }
run $B/vwall_faces.py > $B/vwall_faces.out 2>&1
run $B/vwall_N.py > $B/vwall_N.out 2>&1
run $B/vwall_profiles.py > $B/vwall_profiles.out 2>&1
run $B/vwall_branch.py --branch F --eqs N,Q3,H43,H41,C3,H31,H44,H33,H30 > $B/vwall_branch_F_eqs.out 2>&1
run $B/vwall_branch.py --branch F --eqs N,Q3,H43,H41 --inv 3 --decompose > $B/vwall_branch_F_inv.out 2>&1
{
for args in "--branch F --inv 1 --slice 12345" "--branch F --inv 2 --slice 12345" \
            "--branch F --inv 2 --slice 4242 --char 65521" \
            "--branch G8 --inv 0 --slice 12345" "--branch G8 --inv 1 --slice 12345" \
            "--branch G8 --inv 1 --slice 777" "--branch G8 --inv 1 --slice 4242 --char 65521"; do
  echo "== vwall_branch.py --eqs N,Q3,H43,H41 $args"
  run $B/vwall_branch.py --eqs N,Q3,H43,H41 $args 2>&1 | grep -E "slice X|NO ANSWER|Error|Traceback"
done
} > $B/vwall_slices.out
for p in 32003 65521; do
  run $B/vwall_exc.py --B 1 --prolong 3 --char $p > $B/vwall_exc_B1_$p.out 2>&1
  run $B/vwall_exc.py --B 4 --prolong 3 --char $p > $B/vwall_exc_B4_$p.out 2>&1
  run $B/vwall_exc.py --B 4 --prolong 3 --direct --char $p > $B/vwall_exc_B4_direct_$p.out 2>&1
  run $B/vwall_exc.py --B 4 --prolong 5 --direct --char $p > $B/vwall_exc_B4_direct5_$p.out 2>&1
done
grep -h -E "^B =|component 1" $B/vwall_exc_B*_*.out | cut -c1-200
cat $B/vwall_slices.out
grep -E "round|component" $B/vwall_branch_F_inv.out | cut -c1-120
