#!/usr/bin/env bash
# M32 gx9 batch: re-centring mechanism at F_p-rational invariant stage-9 jets; slices "T u12 u21", primes; output runs/gx9.txt
# usage (repository root): gx9_batch.sh "T u12 u21" p1 p2 ...
sl=$1; shift
tagb=$(echo "$sl" | sed 's/ /_/g; s/-/m/g')
for p in "$@"; do
  tag=gx7s_${tagb}_p$p
  SW_MEM_GB=2 SW_TIMEOUT=600 swarm/sw run M32 swarm/M32/gx7_export_sym.py --p $p --L 9 --tag $tag -- $sl 2>&1 | grep -E "MODEL" | sed "s/^/[$sl p=$p] /" | cut -c1-120 >> swarm/M32/runs/gx9.txt
  SW_MEM_GB=2 SW_TIMEOUT=1500 swarm/sw run M32 swarm/M32/gx9_recentre.py $tag 2>&1 | grep -v "^\[sw\]" | cut -c1-400 >> swarm/M32/runs/gx9.txt
  rm -f swarm/M32/runs/$tag.json
done
