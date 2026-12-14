#!/usr/bin/env bash
# M209: time one variant of the row-3 input check, one Lean process per file, in order.
# usage (from the repository root): swarm/M209/bench/run_variant.sh <variant> <outdir> [lean wrapper...]
#   variant: split  (M205's nine stage modules and its final module, as built by `lake build`)
#            coarse (swarm/M209/bench/lean/Coarse{A,B,C,Final}.lean: three heavy checks, M205's literals)
#            mono   (swarm/M209/bench/lean/Mono.lean: the unsplit check, no literals)
#            fast   (M205's X2 stage, which the fast route shares, then M209's PressureFast{Key,BF,TC,Row3};
#                    BF, TC, Row3 are not in the head after f15dad8: restore them from 122ebcb, bench/README.md)
#            fastdata (M209's literal data module alone; restore as for fast)
#            fastone (swarm/M209/bench/lean/FastOne.lean: the fast route in one check, no literals)
#            data   (M205's literal data modules alone: the export cost)
# Prerequisite: `cd lean-pressure && lake build QS.Lib.PressureInputRow3 QS.Lib.PressureFastRow3 QS.Lib.CertUnit QS.Lib.CertSum` (every import built; explicit targets). On the workstation set
# LEANCMD="../swarm/sw lean-pressure <ID> lake env lean" (default: `lake env lean`). Every file is elaborated with
# `lake env lean` (nothing written); per file: GNU time -v, and a 0.25 s sampler of the lean process
# (VmRSS, RssAnon, RssFile, VmSize) and of the cgroup's memory.current. A run killed by the memory cap shows
# exit 137 (or 143 under some cgroup setups) and is unfinished.
set -u
variant=$1; out=$2; shift 2
wrap=("$@")
mkdir -p "$out"
{ date -u; uname -n; grep -m1 "model name" /proc/cpuinfo; nproc; } > "$out/host_$variant.txt" 2>&1
root=$(pwd)
case $variant in
  split) files="QS/Lib/PressureInputRow3X2.lean QS/Lib/PressureInputRow3EU.lean QS/Lib/PressureInputRow3LO.lean QS/Lib/PressureInputRow3BF.lean QS/Lib/PressureInputRow3PU.lean QS/Lib/PressureInputRow3X3.lean QS/Lib/PressureInputRow3PUX.lean QS/Lib/PressureInputRow3T.lean QS/Lib/PressureInputRow3TV.lean QS/Lib/PressureInputRow3.lean" ;;
  coarse) files="../swarm/M209/bench/lean/CoarseA.lean ../swarm/M209/bench/lean/CoarseB.lean ../swarm/M209/bench/lean/CoarseC.lean ../swarm/M209/bench/lean/CoarseFinal.lean" ;;
  mono) files="../swarm/M209/bench/lean/Mono.lean" ;;
  fast) files="QS/Lib/PressureInputRow3X2.lean QS/Lib/PressureFastKey.lean QS/Lib/PressureFastBF.lean QS/Lib/PressureFastTC.lean QS/Lib/PressureFastRow3.lean" ;;
  fastdata) files="QS/Data/PressureFastRow3Data.lean" ;;
  fastone) files="../swarm/M209/bench/lean/FastOne.lean" ;;
  data) files="QS/Data/PressureInputRow3Data.lean QS/Data/PressureInputRow3DataW.lean QS/Data/PressureInputRow3DataX.lean" ;;
  *) echo "unknown variant $variant"; exit 2 ;;
esac
cgf=/sys/fs/cgroup$(sed -n 's/^0:://p' /proc/self/cgroup)/memory.current
summary="$out/summary_$variant.txt"
: > "$summary"
for f in $files; do
  name=$(basename "$f" .lean)
  log="$out/${variant}_$name.log"
  ( cd lean-pressure && exec "${wrap[@]}" /usr/bin/time -v ${LEANCMD:-lake env lean} -DautoImplicit=false -DrelaxedAutoImplicit=false "$f" ) > "$log" 2>&1 &
  pid=$!
  pr=0; pa=0; pf=0; pv=0; pc=0
  while kill -0 $pid 2>/dev/null; do
    for p in $(pgrep -x lean); do
      s=/proc/$p/status; [ -r "$s" ] || continue
      read r a fl v < <(awk '/^VmRSS/{r=$2} /^RssAnon/{a=$2} /^RssFile/{f=$2} /^VmSize/{v=$2} END{print r+0, a+0, f+0, v+0}' "$s")
      [ "$r" -gt "$pr" ] && pr=$r; [ "$a" -gt "$pa" ] && pa=$a; [ "$fl" -gt "$pf" ] && pf=$fl; [ "$v" -gt "$pv" ] && pv=$v
    done
    if [ -r "$cgf" ]; then c=$(cat "$cgf"); [ "$c" -gt "$pc" ] && pc=$c; fi
    sleep 0.25
  done
  wait $pid; rc=$?
  wall=$(sed -n 's/.*Elapsed (wall clock) time (h:mm:ss or m:ss): //p' "$log")
  user=$(sed -n 's/.*User time (seconds): //p' "$log"); sys=$(sed -n 's/.*System time (seconds): //p' "$log")
  mrss=$(sed -n 's/.*Maximum resident set size (kbytes): //p' "$log")
  errs=$(grep -c "error" "$log")
  echo "$variant $name rc=$rc wall=$wall user=$user sys=$sys maxrss_kB=$mrss sampled_kB: rss=$pr anon=$pa file=$pf vmsize=$pv cgroup_peak_MB=$((pc/1048576)) error_lines=$errs" | tee -a "$summary"
done
