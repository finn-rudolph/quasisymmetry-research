#!/usr/bin/env bash
# Referee diagnosis: which kernel check of the lane's generated FifthStage14 (type 1, degree 4) exceeds the 3 GB cap.
# Variants: cutN = truncated after line N with all four checks sorry; advX = advance4 cut after step X;
# kX = only check X kept (truncated before advance4). Variants keep one `decide +kernel` and replace the others by sorry. Peak RSS is polled every second.
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
D=/tmp/claude-1000/s/540343430912/scratchpad/tree/swarm/X324/diag
OUT=swarm/X324/review/diag14.txt
: > $OUT
for v in "$@"; do
  t0=$SECONDS
  bash swarm/X324/review/lean1.sh $D $D/$v.lean $D/$v.olean > $D/$v.log 2>&1 &
  w=$!; peak=0
  while kill -0 $w 2>/dev/null; do
    r=$(ps -eo rss,args | grep "[l]ean -R $D" | grep "$v.lean" | awk '{s+=$1} END {print s+0}')
    [ "$r" -gt "$peak" ] && peak=$r
    if [ "$r" -gt 2700000 ]; then  # watchdog: stop before the shared 3 GB cap
      for p in $(ps -eo pid,args | grep "[l]ean -R $D" | grep "$v.lean" | awk '{print $1}'); do kill $p; done
      echo "$v stopped by watchdog above 2.7 GB" >> $D/$v.log
    fi
    sleep 1
  done
  wait $w; rc=$?
  st=ok; grep -q "Killed" $D/$v.log && st=KILLED; grep -q "watchdog" $D/$v.log && st=STOPPED_2.7GB; grep -q "error:" $D/$v.log && st=ERROR
  printf '%s rc=%s %s %ss peak_rss=%.2fGB\n' "$v" "$rc" "$st" "$((SECONDS-t0))" "$(echo "$peak/1048576" | bc -l)" | tee -a $OUT
done
