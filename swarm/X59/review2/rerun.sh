#!/usr/bin/env bash
# Referee reruns for X59, turn 2. Usage:
#   swarm/X59/review2/rerun.sh <scratch copy of swarm/X59/lane>  > swarm/X59/review2/rerun.log
set -u
S=${1:?scratch copy of swarm/X59/lane}
cd "$(dirname "$0")/../../.." || exit 1
run() { /usr/bin/time -f "[wall %e s, max RSS %M KB, exit %x]" timeout 590 swarm/sw run X59 "$@" 2>&1 | grep -v "since your last sync"; }
echo "# X59 turn-2 referee reruns, $(date -Iseconds), via swarm/sw run X59 (cores 0-7)"
echo
echo "## lane scripts on a scratch copy of lane/ (sha256 sums must match lane/SHA256SUMS.txt)"
(cd "$S" && sha256sum -c SHA256SUMS.txt)
for f in "$S/check.py" "$S/check_real.py"; do echo; echo "## lane $(basename "$f")"; run "$f"; done
for f in series_check.py check_local.py; do echo; echo "## review2/$f"; run swarm/X59/review2/$f; done
echo; echo "## review2/elimination.py: validation of N1..N3 against an independent series evaluation"
run swarm/X59/review2/elimination.py 1 3 validate 1000003
echo; echo "## review2/elimination.py: control, two conditions only (expected dimension 2: nonempty fibres)"
run swarm/X59/review2/elimination.py 1 2 generic 32003
for args in "1 3 generic 32003" "2 3 generic 32003" "3 3 generic 1000003" "4 3 stell 32003" "5 3 stell 1000003" \
            "6 3 gzero 32003" "7 3 gzero 1000003"; do
  echo; echo "## review2/elimination.py $args"; run swarm/X59/review2/elimination.py $args
done
echo; echo "## invariance: does V(N1,N2,N3) contain flow-invariant curves? (fix one coordinate; add N4 = N3')"
for args in "1 3 generic 32003 inv" "4 3 stell 32003 inv" "6 3 gzero 32003 inv" "8 3 helix 32003 inv"; do
  echo; echo "## review2/elimination.py $args"; run swarm/X59/review2/elimination.py $args
done
