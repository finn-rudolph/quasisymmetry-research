#!/usr/bin/env bash
# Referee: hF=0 face samples at decay orders r = p/(2d) in the referee's engine (alt1_corner_faces.py).
cd /home/d92/Code/mhd
O=swarm/X75/review
log=$O/faces_samples.log; : > $log
run() { tag=$1; shift; SW_MEM_GB=3 SW_TIMEOUT=1500 swarm/sw run X75 $O/alt1_corner_faces.py --hzero "$@" > $O/faces_$tag.txt 2>&1
        echo "== $tag $*" >> $log; grep -E "raise N|correction-free False|equations per|char 0|killed|Error" $O/faces_$tag.txt | cut -c1-300 >> $log; }
run r1-3 --d 3 --p 2 --guard XLV --all --N 12
run r2-3 --d 3 --p 4 --guard XLV --all --N 12
run r3-2 --d 1 --p 3 --guard XLV --all --N 12
run r1-6 --d 3 --p 1 --guard XLV --all --N 12
run r1-2_first --d 1 --p 1 --guard XLV --N 12
echo DONE >> $log
