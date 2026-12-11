#!/usr/bin/env bash
# Time individual frozen checker proofs, each in its own authorized Lean run.
# bash swarm/X106/replay.sh <module-name ERE> <seconds per job> [max total minutes] [repeat]
set -u
cd "$(dirname "$0")/../.." || exit 2
out=scratch/X106/replays
mkdir -p "$out"
pattern=${1:?module name regex required}
cutoff=${2:-90}
end=$((SECONDS + 60 * ${3:-55}))
errors=0
cg=$(sed -n 's/^0:://p' /proc/self/cgroup)
events=/sys/fs/cgroup$cg/memory.events
for path in lean/QS/Proofs/{NZero*,M152*,M155*,M164*}.lean; do
  [[ -f $path ]] || continue
  name=${path##*/}
  name=${name%.lean}
  [[ $name =~ $pattern ]] || continue
  case $name in M155Alt1R2FiniteClosings|NZeroC3D135N560Accept|NZeroC3D123N560Accept|M164NormsAccept) continue;; esac
  [[ ! -f $out/$name.tsv || ${4:-} == repeat ]] || continue
  if (( SECONDS >= end )); then echo 'Batch time budget reached'; exit 3; fi
  begin=$SECONDS
  before=$(awk '$1=="oom_kill" {print $2}' "$events")
  SW_CORES=12-15 SW_MEM_GB=6 SW_TIMEOUT=$cutoff LEAN_NUM_THREADS=1 swarm/sw lean X106 lake build "QS.Proofs.$name" > "$out/$name.txt" 2>&1
  rc=$?
  after=$(awk '$1=="oom_kill" {print $2}' "$events")
  printf '%s\t%d\t%d\t%d\n' "$name" "$rc" "$((SECONDS-begin))" "$((after-before))" | tee "$out/$name.tsv"
  if (( rc != 0 )); then errors=1; fi
done
if (( errors )); then exit 3; fi
