#!/usr/bin/env bash
# Continuation referee (stationary wall): rerun of every cited command on the prepared copy.
# Output: rerun/<tag>.out/.err, timing and comparison in rerun/TIMES.txt
cd "${REPO:?set REPO to the repository root}"
W=${W:?set W to a git-archive copy of HEAD}
OUT=swarm/X78/review/cont/wall/rerun
filt() { grep -v 'peak\|elapsed\| s;\|seconds\|time\|Time' "$1"; }
run() { # tag transcript script args...
  local tag=$1 ref=$2; shift 2
  local script=$1; shift
  local t0=$(date +%s.%N)
  env PYTHONPATH=$W SW_CORES=15 SW_MEM_GB=${MEM:-1} SW_TIMEOUT=900 swarm/sw run X78 $W/$script "$@" > $OUT/$tag.out 2> $OUT/$tag.err
  local rc=$? t1=$(date +%s.%N)
  local cmp=noref
  if [ -n "$ref" ] && [ -f swarm/X78/$ref ]; then
    if diff -q <(filt swarm/X78/$ref) <(filt $OUT/$tag.out) >/dev/null; then cmp=SAME; else cmp=DIFF; fi
  fi
  printf "%s rc=%s %.1fs %s :: %s %s\n" $tag $rc $(echo "$t1-$t0"|bc) $cmp "$script" "$*" >> $OUT/TIMES.txt
}
: > $OUT/TIMES.txt
run sqwall square_wall.txt swarm/X78/square_wall.py
run harm wall_harmonics.txt swarm/X78/wall_harmonics.py
run inv1 wall_invariant_linear.txt swarm/X78/wall_invariant.py 1 --steps 1
run inv2 wall_invariant_quadratic.txt swarm/X78/wall_invariant.py 2 --steps 1
run statchk wall_stationary_check.txt swarm/X78/wall_stationary_check.py
run invexc "" swarm/X78/wall_invariant.py exceptional
run invstat "" swarm/X78/wall_invariant.py stationary
run spec wall_spectrum.txt swarm/X78/wall_spectrum.py
run ord0 wall_order_one.txt swarm/X78/wall_order_one.py
run ord1 wall_order_one_case1.txt swarm/X78/wall_order_one.py --case 1
run ord2 wall_order_one_case2.txt swarm/X78/wall_order_one.py --case 2
run rank1 wall_rank_case1.txt swarm/X78/wall_order_one.py --case 1 --log-rank
run rank3 wall_rank_case3.txt swarm/X78/wall_order_one.py --case 3 --log-rank
run irr wall_irr_second.txt swarm/X78/wall_irr_second.py --time 45
run irrB2 wall_B2_second.txt swarm/X78/wall_irr_second.py --B 2 --time 45
run exc wall_exceptional.txt swarm/X78/wall_exceptional.py
run excj12 wall_exc_first_1_2.txt swarm/X78/wall_exceptional_jets.py 1 2 1 --last --rows C3 L4_W11 W30 W31 H30 H40
run excj42 wall_exc_first_4_2.txt swarm/X78/wall_exceptional_jets.py 4 2 1 --last --rows C3 L4_W11 W30 W31 H30 H40
run excj443 wall_exc_first_4_43.txt swarm/X78/wall_exceptional_jets.py 4 4/3 1 --last --rows C3 L4_W11 W30 W31 H30 H40
run audit wall_exceptional_audit.txt swarm/X78/wall_exceptional_audit.py
run x75 wall_x75_plain.txt swarm/X75/alt1_jets.py 2 4 --fast --time 20
run speedc speed_corner.txt swarm/X78/speed_corner.py
run blogs1 bounded_logs_1.txt swarm/X78/bounded_logs.py 1 3
run blogs2 bounded_logs_2.txt swarm/X78/bounded_logs.py 2 2
run blogsA bounded_logs_affine.txt swarm/X78/bounded_logs.py 2 1 --affine-zero
run logfaces logarithmic_faces.txt swarm/X78/logarithmic_faces.py
echo DONE >> $OUT/TIMES.txt
