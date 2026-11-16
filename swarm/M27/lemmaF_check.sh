#!/usr/bin/env bash
# All machine checks behind Lemma F (theorem.md Sec. 2), about 5 minutes; prints the decisive lines.
cd "$(dirname "$0")/../.."
swarm/sw run M27 swarm/M27/fx6_symmetric_identity.py | grep -E "IDENTICALLY|NOT ZERO|ALL OK|FAILED"
SW_TIMEOUT=1800 swarm/sw run M27 swarm/M27/fx2_fuchs_sym.py --K 3 --C 2 --NA 7 --tag fx2full > swarm/M27/runs/fx2full_K3_C2_NA7.txt
swarm/sw run M27 swarm/M27/fx7_assert.py | tail -1
swarm/sw run M27 swarm/M27/fx4_remainder.py | grep -v "^\[sw\]"
for j in 2 3 4 6 7; do
  swarm/sw run M27 swarm/M27/fx3_check.py $j 1 | grep -E "^j =|ALL OK|FAILED"      # (for j = 2 the entry D11_im X^(j-3) is void)
  swarm/sw run M27 swarm/M27/fx3_check.py $j 2 2 | grep -E "ALL OK|FAILED"
done
