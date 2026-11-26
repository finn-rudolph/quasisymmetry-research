#!/usr/bin/env bash
# M93 prior-art check: the cheap measurements of PRIOR_ART.md ("Cheapest decisive first test"), each logged into
# swarm/M93/prior/runs/. Run from the repository root; every computation through swarm/sw run M93 (cores 0-3).
# Inputs: M88's T3 generator outputs on the workstation, swarm/M88/scratch/gen3/core3_65521.pkl (three-parameter
# core) and core3l_65521.pkl (calibration line), regenerable by `bash swarm/M88/cluster/gen3.sh 65521 <dir>`
# (w11all_65521.ms from the same run has sha256 2e0d72b8..., the input of M88/W11ALL).
set -u
C3=${C3:-swarm/M88/scratch/gen3/core3_65521.pkl}; CL=${CL:-swarm/M88/scratch/gen3/core3l_65521.pkl}
R=swarm/M93/prior/runs; mkdir -p "$R"
export M93_SCR=${M93_SCR:-/tmp}
run() { local out=$1; shift; echo "### $(date '+%F %T') $*" >> "$R/$out"; swarm/sw run M93 "$@" 2>&1 | grep -v '^\[sw\]' >> "$R/$out"; }
SW_TIMEOUT=900 run wscan.txt swarm/M93/prior/wscan.py "$CL" --at 12345 --box 1..4
SW_TIMEOUT=900 run wscan.txt swarm/M93/prior/wscan.py "$CL" --at 12345 --box 1..9
SW_TIMEOUT=900 run wscan.txt swarm/M93/prior/wscan.py "$C3" --at 12345,23456,34567 --box 1..6
SW_TIMEOUT=900 run binf_points.txt swarm/M93/prior/binf.py "$CL" --w 3,2,4,3,5 --at 12345 --timeout 300
SW_TIMEOUT=900 run binf_points.txt swarm/M93/prior/binf.py "$CL" --w 2,1,3,2,2 --at 12345 --minass 1 --timeout 300
SW_TIMEOUT=900 run binf_points.txt swarm/M93/prior/binf.py "$C3" --w 2,1,3,2,2 --at 12345,23456,34567 --minass 1 --timeout 300
SW_TIMEOUT=900 run binf_points.txt swarm/M93/prior/binf.py "$C3" --w 2,1,3,2,2 --at 3,5,7 --minass 1 --timeout 300
SW_TIMEOUT=900 run topprimes.txt swarm/M93/prior/topprimes.py "$C3" 2,1,3,2,2 12345,23456,34567
for J in 0 1 2 3 4; do SW_TIMEOUT=900 run chartk_line.txt swarm/M93/prior/chartk.py "$CL" --w 2,1,3,2,2 --chart $J --timeout 500; done
for E in "s0 zero 12345,23456" "g0 zero 12345,34567" "h0 zero 23456,34567" "s0 inf 12345,23456" "g0 inf 12345,34567" "h0 inf 23456,34567"; do
  set -- $E; SW_MEM_GB=5 SW_TIMEOUT=900 run pedge.txt swarm/M93/prior/pedge.py "$C3" --dir $1 --end $2 --at $3 --timeout 400 --mem 1.6
done
for E in "s0 zero -2/11" "g0 zero 7/2" "t inf inf"; do
  set -- $E; SW_MEM_GB=5 SW_TIMEOUT=900 run pedge.txt swarm/M93/prior/pedge.py "$CL" --dir $1 --end $2 --at=$3 --timeout 400 --mem 3.0
done
for E in "s0 12345,23456" "h0 23456,34567" "g0 12345,34567"; do set -- $E; SW_TIMEOUT=900 run edgeprimes.txt swarm/M93/prior/edgeprimes.py "$C3" $1 $2; done
SW_MEM_GB=5 SW_TIMEOUT=900 run unit3.txt swarm/M93/prior/unit3.py "$C3" --w 2,1,3,2,2 --chart 2 --k 1 --timeout 600 --mem 3.5
SW_MEM_GB=5 SW_TIMEOUT=900 run unit3.txt swarm/M93/prior/unit3.py "$C3" --w 2,1,3,2,2 --chart 1 --k 3 --fixh0 3 --timeout 600 --mem 3.5
