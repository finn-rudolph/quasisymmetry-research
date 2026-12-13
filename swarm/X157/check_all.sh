#!/usr/bin/env bash
# From the repository root: bash swarm/X157/check_all.sh
# Every calculation uses the lane wrapper, sequentially, and is compared
# byte for byte to its tracked transcript. No transcript is overwritten.
set -uo pipefail
export SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
lane=swarm/X157
for name in disk geometry controls vcheck family vpolar vcharts vcompare \
            vzero vfast vsmall vmatched linear_check momcheck \
            lproject lregular lhigh lpole
do
  printf 'Checking %s\n' "$name"
  if ! swarm/sw run X157 -u "$lane/$name.py" | cmp "$lane/$name.txt" -
  then
    printf 'Failed execution or differing transcript for %s. Run it alone to inspect.\n' "$name" >&2
    exit 3
  fi
  printf 'Matched %s.txt\n' "$name"
done
printf 'All 18 X157 checks matched.\n'
