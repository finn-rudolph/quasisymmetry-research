#!/usr/bin/env bash
# (AX) on numeric slices (M25's variables, ax1_axis_orders.py), nominal stage 10, both parts.
# usage: ax_sweep.sh "<h0,g0 pairs...>" "<primes>" "<s0 values for part (i)>"
cd "$(dirname "$0")/../.."
out=swarm/M27/runs/ax_sweep.txt
for p in $2; do
  for hg in $1; do
    h0=${hg%,*}; g0=${hg#*,}
    tag=axsw_${p}_$$
    # part (ii): s0 = 0
    SW_TIMEOUT=600 swarm/sw run M27 swarm/M27/ax1_axis_orders.py --L 10 --h0 $h0 --g0 $g0 --p $p --tag $tag --jmax 1 > /dev/null 2>&1
    res=""
    for f in swarm/M27/runs/${tag}_L10_*.ms; do
      [ -e "$f" ] || continue
      r=$(swarm/M27/msrun.sh $f 300 3 | sed 's/.*MB: //')
      t=$(basename $f .ms); t=${t##*_}
      res="$res $t:$r;"
      rm -f $f $f.out
    done
    echo "(ii) p=$p (h0,g0)=($h0,$g0) s0=0:$res" >> $out
    # part (i): s0 != 0
    for s0 in $3; do
      SW_TIMEOUT=600 swarm/sw run M27 swarm/M27/ax1_axis_orders.py --L 10 --h0 $h0 --g0 $g0 --s0 $s0 --p $p --tag $tag --jmax -1 > /dev/null 2>&1
      f=swarm/M27/runs/${tag}_L10_base.ms
      r=$(swarm/M27/msrun.sh $f 300 3 | sed 's/.*MB: //')
      echo "(i)  p=$p (h0,g0,s0)=($h0,$g0,$s0): base $r" >> $out
      rm -f swarm/M27/runs/${tag}_L10_*.ms swarm/M27/runs/${tag}_L10_*.ms.out
    done
  done
done
echo "## sweep done $(date +%H:%M)" >> $out
