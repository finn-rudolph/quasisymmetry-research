#!/usr/bin/env bash
# Last updated 2026-11-24 13:50 by M85 (Claude Fable 5.2)
# M85: local queue: (T2f) of the corner units with theta = T: vtT (28 primes), then 44 more primes for utT and its
# verification with 72 primes. Each step is one `swarm/sw run` of at most 3400 s. Logs in swarm/M85/runs/.
set -u
. swarm/M85/work/units85.sh
VAL=65521,65519,1000003
{
  echo "== frecon.py vtT k=1 (theta = T), degrevlex with t a variable, 28 CRT primes; $(date)"
  SW_TIMEOUT=3400 swarm/sw run M85 swarm/M85/work/frecon.py swarm/M85/scratch swarm/M85/scratch vtT "$U_vtT" 1 \
    swarm/M83/scratch/rows_Q_full.json swarm/M83/scratch "$CRT28" "$VAL" ffam 2>&1 | grep --line-buffered -v '^\[sw\] [0-9]'
  date
} > swarm/M85/runs/frecon_vtT_k1.txt 2>&1
swarm/M85/work/fams_local.sh utT 1 drl 72 3 300 > swarm/M85/runs/fams_utT_k1_drl_more.txt 2>&1
{
  echo "== frecon.py utT k=1 (theta = T), degrevlex with t a variable, 72 CRT primes; $(date)"
  SW_TIMEOUT=3400 swarm/sw run M85 swarm/M85/work/frecon.py swarm/M85/scratch swarm/M85/scratch utT "$U_utT" 1 \
    swarm/M83/scratch/rows_Q_full.json swarm/M83/scratch "$CRT28,$CRT_MORE" "$VAL" ffam 2>&1 | grep --line-buffered -v '^\[sw\] [0-9]'
  date
} > swarm/M85/runs/frecon_utT_k1.txt 2>&1
