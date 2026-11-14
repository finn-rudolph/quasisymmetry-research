#!/usr/bin/env bash
# stallwait.sh LOG TAG N PCT [MAXIT]: block until the boz3 run writing LOG has stalled (total fell by less than PCT %
# over its last N iterations) or reached MAXIT iterations or ended; then kill it (pattern: boz3.py ... TAG) and
# print the last iterations.  Used to chain runs without babysitting.
log=$1; tag=$2; n=$3; pct=$4; maxit=${5:-1000}
while true; do
  if grep -qE "^done|Traceback|stopped after|no damping" "$log"; then break; fi
  cnt=$(grep -c "  it " "$log")
  if [ "$cnt" -ge "$maxit" ]; then break; fi
  if [ "$cnt" -gt "$n" ]; then
    st=$(grep "  it " "$log" | awk '{for(i=1;i<=NF;i++) if($i=="total") print $(i+1)}' | tail -n $((n + 1)) | awk 'NR==1{a=$1} END{print (a/$1 - 1) * 100}')
    if awk -v s="$st" -v p="$pct" 'BEGIN{exit !(s < p)}'; then echo "stalled: $st % over $n its"; break; fi
  fi
  sleep 20
done
pkill -f "boz3.py .* ${tag}\$" && echo "killed $tag"
sleep 2
swarm/M13/tl.sh "$log" 4
