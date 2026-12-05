#!/usr/bin/env bash
# Late X78 referee (addendum 2026-12-05): rerun every own check of review/late on HEAD and compare with the saved
# transcripts, ignoring timing lines. Output: review/late/rerun/<tag>.out, TIMES.txt (rc, seconds, SAME/DIFF).
cd "${REPO:?set REPO to the repository root}"
L=swarm/X78/review/late; OUT=$L/rerun; mkdir -p $OUT
filt() { grep -v 'time\| s$\|[0-9] s;\|jets done' "$@" | sed 's/ [0-9.]* s$//'; }
run() { local tag=$1; shift; local t0=$(date +%s.%N)
  env SW_CORES=${CORES:-0-7} SW_MEM_GB=3 SW_TIMEOUT=1800 swarm/sw run X78 "$@" > $OUT/$tag.out 2> $OUT/$tag.err
  local rc=$? t1=$(date +%s.%N)
  printf "%s rc=%s %.1fs :: %s\n" $tag $rc $(echo "$t1-$t0"|bc) "$*" >> $OUT/TIMES.txt; }
cmp() { local ref=$1; shift
  if diff -q <(filt $L/$ref) <(for t in "$@"; do filt $OUT/$t.out; done) >/dev/null; then r=SAME; else r=DIFF; fi
  echo "compare $ref: $r" >> $OUT/TIMES.txt; }
: > $OUT/TIMES.txt
run stat_c3 $L/own_stationary.py c3;   cmp own_stationary_c3.txt stat_c3
run stat_w11 $L/own_stationary.py w11; cmp own_stationary_w11.txt stat_w11
run act_c3 $L/own_active.py c3;        cmp own_active_c3.txt act_c3
run act_w11 $L/own_active.py w11;      cmp own_active_w11.txt act_w11
run onepos $L/own_oneposition.py;      cmp own_oneposition.txt onepos
run frenet $L/own_frenet.py --compare-lane; cmp own_frenet_compare.txt frenet
run axial_sym $L/own_axial.py --omF-symbolic
run axial $L/own_axial.py 2;           cmp own_axial.txt axial_sym axial
run ties_lo $L/own_ties.py 3 12
run ties_hi $L/own_ties.py 13 23;      cmp own_ties.txt ties_lo ties_hi
run ties_diag $L/own_ties.py --diag;   cmp own_ties_diag.txt ties_diag
run lines $L/own_tiederiv.py lines 23
run half $L/own_tiederiv.py half
run corner $L/own_tiederiv.py corner;  cmp own_tiederiv.txt lines half corner
run support $L/own_support.py;         cmp own_support.txt support
