#!/usr/bin/env bash
# M123: scan the Macaulay degree D of a curve system in (w, t) for the identity sum c_i f_i = 1, mod p.
# usage: bash swarm/M123/lane/scan_macaulay.sh P Q E WEIGHTS "D1 D2 ..." [extra args for macaulay.py]
# (from the repository root; runs every step through swarm/sw run M123)
set -u
P=$1; Q=$2; E=$3; WTS=$4; DS=$5; shift 5
S=swarm/M123/scratch/lane; F=swarm/M123/scratch/brief/m119/full_residuals.txt
for D in $DS; do
  M=$S/mac_$(echo "$P_$Q_$E_$WTS" | md5sum | cut -c1-8)_$D.txt
  swarm/sw run M123 swarm/M123/lane/macaulay.py $F $P $Q $E $D --weights $WTS --out $M "$@" 2>&1 | grep -v '^\[sw\]'
  SW_MEM_GB=4 SW_TIMEOUT=1800 THREADS=8 swarm/sw run M123 -c "import subprocess,sys; sys.exit(subprocess.run(['$S/graded_capped','$M','$M.deg','t','0','1']).returncode)" 2>&1 | grep -v '^\[sw\]' | grep "rank"
  rm -f $M $M.deg
done
