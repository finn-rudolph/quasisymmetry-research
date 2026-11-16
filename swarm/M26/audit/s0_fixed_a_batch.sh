#!/usr/bin/env bash
# M26: (S0) at stage 9 with (h, omega) free, for fixed values of a (X29's ParametricModel + M22's line conditions, no
# pseudo-elimination, no guards), then the exceptional parameter set of each non-unit test (s0_analyse.py).
# usage: swarm/M26/audit/s0_fixed_a_batch.sh "<a values>" "<primes>" <scratch dir> <output file>
cd "$(dirname "$0")/../../.." || exit 1
S=$3; out=$4
for p in $2; do
  for a in $1; do
    echo "=== a = $a, (h, omega) free, t = -r, k = 1, stage 9, zero strain and W = 0 along the line, no guards, p = $p" >> "$out"
    SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M26 -u swarm/M26/audit/s0_param.py --pars=$a,1,1,1,-1 --free h,omega --prime $p \
        --quiet --nopseudo --solve "$S" --seconds 600 2>&1 | grep "^TEST\|Error\|Traceback" | cut -c1-160 >> "$out"
    tag=$(echo "$a" | sed 's#/#o#; s#-#m#')
    SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M26 -u swarm/M26/audit/s0_analyse.py "$S"/s0par_${tag}_1_1_1_m1_homega_ux_110_p$p.ms \
        "$S"/s0par_${tag}_1_1_1_m1_homega_ux_101_p$p.ms 2>&1 | grep -v '^\[sw\]' >> "$out"
  done
done
