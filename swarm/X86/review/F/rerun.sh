#!/usr/bin/env bash
# Fork F reruns (review raw table), sequential; output into review/F/rerun_<name>.txt and a timing log.
cd "$(dirname "$0")/../../../.." || exit 1
OUT=swarm/X86/review/F
run() { # name expected script args...
  local name=$1 exp=$2; shift 2
  local t0=$(date +%s)
  SW_CORES=4-5 SW_MEM_GB=1 SW_TIMEOUT=${TO:-1800} swarm/sw run X86 "$@" > $OUT/rerun_$name.txt 2> $OUT/rerun_$name.err
  local rc=$? t1=$(date +%s)
  local verdict="no-reference"
  if [ -n "$exp" ]; then
    if cmp -s $OUT/rerun_$name.txt swarm/X86/$exp; then verdict="IDENTICAL to $exp"; else verdict="DIFFERS from $exp"; fi
  fi
  echo "$name rc=$rc $((t1-t0))s $verdict :: $*" >> $OUT/rerun_times.txt
}
run first_cubic first_cubic.txt swarm/X86/half_probe.py review first 3 keys=H41,H42,DW30,DW31
run divided divided_review.txt swarm/X86/divided.py review
run covectors covectors.txt swarm/X86/covectors.py review
run first_points first_points_review.txt swarm/X86/first_points.py review
run transverse_coeff transverse_coeff.txt swarm/X86/transverse_coeff.py review
run angular_U0 zero_angular.txt swarm/X86/angular.py review U0
run angular_V0 reflected_angular.txt swarm/X86/angular.py review V0
run angular_second second_angular.txt swarm/X86/angular.py review second
run level4_U0 zero_transverse_review.txt swarm/X86/level4.py review U0
run level4_V0 zero_transverse_reflected_review.txt swarm/X86/level4.py review V0
run level4_second second_transverse_review.txt swarm/X86/level4.py review second
run first_exceptional first_exceptional_review.txt swarm/X86/first_exceptional.py review
run blowup4 first_exceptional_transverse.txt swarm/X86/blowup4.py review first_exceptional_lex.txt
run spatial spatial_review.txt swarm/X86/spatial.py review
run origin_symbols origin_symbols_review.txt swarm/X86/origin_symbols.py review
echo "ALL DONE" >> $OUT/rerun_times.txt
