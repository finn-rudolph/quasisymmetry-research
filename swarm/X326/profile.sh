#!/usr/bin/env bash
# From the repository root. Rebuild only named targets and record sampled
# per-process high water marks, with anonymous and file-backed RSS for context.
set -euo pipefail
export SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=2400
scratch=$(mktemp -d lean-pressure/scratch/X326-profile-XXXXXXXX)
echo "$scratch"
test "$#" -gt 0
for mod in "$@"; do
  [[ "$mod" =~ ^QS\.Proofs\.[[:alnum:]_]+$ ]]
  trace=lean-pressure/.lake/build/lib/lean/${mod//.//}.trace
  if test -f "$trace"; then mv "$trace" "$scratch/"; fi
done
/usr/bin/time -v swarm/sw lean-pressure X326 lake build "$@" >"$scratch/build.log" 2>&1 &
pid=$!
start=$SECONDS
while ((SECONDS-start < 2700)) && kill -0 "$pid" 2>/dev/null; do
  ps -eo pid=,ppid=,comm=,args= | awk -v root="$pid" '
    {parent[$1]=$2}
    $3=="lean" || $3=="lake" {
      mod[$1]=$3
      if ($3=="lean" && match($0,/QS\/Proofs\/[[:alnum:]_]+\.lean/)) mod[$1]=substr($0,RSTART+10,RLENGTH-15)
    }
    END {
      for (p in mod) {
        a=p
        while (a>1 && a!=root) a=parent[a]
        if (a==root) print p,mod[p]
      }
    }' | while read -r child mod; do
        awk -v mod="$mod" -v child="$child" '
        /^VmHWM:/ {peak=$2}
        /^RssAnon:/ {anon=$2}
        /^RssFile:/ {file=$2}
        END {if (peak>0) print mod,child,peak,anon,file}' "/proc/$child/status" 2>/dev/null || true
      done >> "$scratch/samples"
  sleep 0.25
done
wait "$pid" || { tail -30 "$scratch/build.log"; exit 1; }
bash swarm/X326/summarize.sh "$scratch/build.log" >"$scratch/times.txt"
{
  cat "$scratch/times.txt"
  echo "Sampled maxima in KiB per process, sorted by high water mark"
  echo "Module VmHWM RssAnon RssFile"
  awk '$3>hwm[$2] {hwm[$2]=$3; name[$2]=$1} $4>anon[$2] {anon[$2]=$4} $5>file[$2] {file[$2]=$5}
       END {for (p in hwm) print name[p],hwm[p],anon[p],file[p]}' "$scratch/samples" | sort -k2nr
} >"$scratch/profile.txt"
tail -10 "$scratch/times.txt"
sed -n '/^Module VmHWM/,+10p' "$scratch/profile.txt"
