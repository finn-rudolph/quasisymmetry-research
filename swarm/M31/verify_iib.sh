#!/usr/bin/env bash
# (AX)(ii-b) off the line 16 h0 + g0 = 0 (charts A, B, C) and on it given s1 = 0 (chart D2): regenerate the raw conditions, check that they are the certified ones, and run
# both independent checkers on the three chart certificates.   usage: swarm/M31/verify_iib.sh   (from the repository root)
cd "$(dirname "$0")/../.." || exit 1
set -e
R=swarm/M31/runs; C=swarm/M31/cert
mkdir -p $R
swarm/sw run M31 swarm/M31/qexp.py --L 9 --n2zero 1 --tag iib | tail -1
swarm/sw run M31 swarm/M31/qexp.py --L 9 --n2zero 1 --h0 0 --tag iib_h0 | tail -1
swarm/sw run M31 swarm/M31/qexp.py --L 9 --n2zero 1 --g0 '*-16' --tag iib_A | tail -1
cmp $R/iib_L9.json $C/iib_L9.json && cmp $R/iib_h0_L9.json $C/iib_h0_L9.json && cmp $R/iib_A_L9.json $C/iib_A_L9.json && echo "raw conditions regenerated: identical to the certified dumps"
cat $C/cert_iib_A.slp.xz.part* | xz -d > $R/cert_iib_A.slp
cp $C/cert_iib_B.slp $C/cert_iib_C.slp $C/cert_iib_D2.slp $R/
sha256sum $R/cert_iib_A.slp $R/cert_iib_B.slp $R/cert_iib_C.slp $R/cert_iib_D2.slp
for c in A B C D2; do
  swarm/sw run M31 swarm/M31/slp_verify.py $R/cert_iib_$c.slp
  SW_TIMEOUT=3000 swarm/sw run M31 swarm/M31/slp2singular.py $R/cert_iib_$c.slp
done
