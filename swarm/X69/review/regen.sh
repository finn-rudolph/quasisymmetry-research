#!/usr/bin/env bash
# X69 referee: regenerate the stage-11 three-parameter core mod 65521 and rerun the line probe (cores 12-15).
# usage (repository root): swarm/X69/review/regen.sh SCRATCH_DIR
set -u
S=$1; R=swarm/X69/review; B=swarm/X69/brief
export X69_WORK=$S
/usr/bin/time -v env SW_TIMEOUT=1200 swarm/sw run X69 swarm/M60/exp60.py 11 sym sym sym $S/raw_L11_sss.json 2>&1 | grep -E "EXPORTED|Elapsed|Maximum resident"
sha256sum $S/raw_L11_sss.json
/usr/bin/time -v env SW_TIMEOUT=1200 swarm/sw run X69 swarm/M60/core60.py $S/raw_L11_sss.json 65521 t u v $S/core_all_65521.pkl --order lin 2>&1 | grep -E "core:|WROTE|Elapsed|Maximum resident"
swarm/sw run X69 $B/restrict.py $S/core_all_65521.pkl 3:5:7 $S/core_line357.pkl
swarm/sw run X69 $B/restrict.py $S/core_all_65521.pkl 2:7:3 $S/core_line273.pkl
W='s1v=3,nr2=2,nr3=4,ni2=3,ni3=5,t=1,u=1,v=1'
SW_TIMEOUT=1200 swarm/sw run X69 $B/probe_core.py $S/core_line357.pkl 35 --w $W --s32
SW_TIMEOUT=1200 swarm/sw run X69 $B/probe_core.py $S/core_line357.pkl 36 --w $W --s32 --parity 0
SW_TIMEOUT=1200 swarm/sw run X69 $B/probe_core.py $S/core_line273.pkl 35 --w $W --s32
SW_TIMEOUT=1200 swarm/sw run X69 $B/probe_core.py $S/core_line273.pkl 36 --w $W --s32 --parity 0
