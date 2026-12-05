#!/usr/bin/env bash
# Verdict-5 reading referee: lane commands of bounded_speed_divisor.md / logarithmic_unbounded.md, rerun on HEAD,
# and the own checks of review/v5. Output: review/v5/rerun/<tag>.out, TIMES.txt (rc, seconds, SAME/DIFF vs the lane's
# transcript, ignoring timing, memory and script-hash lines).
cd "${REPO:?set REPO to the repository root}"
OUT=swarm/X78/review/v5/rerun; mkdir -p $OUT
filt() { grep -v 'peak\|elapsed\| s;\|seconds\|time\|Time\|sha256' "$1"; }
run() { local tag=$1 ref=$2; shift 2; local t0=$(date +%s.%N)
  env SW_CORES=${CORES:-4-7} SW_MEM_GB=2 SW_TIMEOUT=1800 swarm/sw run X78 "$@" > $OUT/$tag.out 2> $OUT/$tag.err
  local rc=$? t1=$(date +%s.%N) cmp=noref
  if [ -n "$ref" ]; then if diff -q <(filt $ref) <(filt $OUT/$tag.out) >/dev/null; then cmp=SAME; else cmp=DIFF; fi; fi
  printf "%s rc=%s %.1fs %s :: %s\n" $tag $rc $(echo "$t1-$t0"|bc) $cmp "$*" >> $OUT/TIMES.txt; }
: > $OUT/TIMES.txt
run speedc swarm/X78/speed_corner.txt swarm/X78/speed_corner.py
run blogs1 swarm/X78/bounded_logs_1.txt swarm/X78/bounded_logs.py 1 3
run blogs2 swarm/X78/bounded_logs_2.txt swarm/X78/bounded_logs.py 2 2
run blogsA swarm/X78/bounded_logs_affine.txt swarm/X78/bounded_logs.py 2 1 --affine-zero
run logfaces swarm/X78/logarithmic_faces.txt swarm/X78/logarithmic_faces.py
for p in bounded sqrt xpole wfaces parity; do run faces_$p swarm/X78/review/v5/own_v5_faces_$p.txt swarm/X78/review/v5/own_v5_faces.py $p; done
