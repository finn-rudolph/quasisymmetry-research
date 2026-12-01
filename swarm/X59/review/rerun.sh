#!/usr/bin/env bash
# Referee reruns for X59. Usage: swarm/X59/review/rerun.sh <scratch copy of swarm/X59/lane>  > swarm/X59/review/rerun.log
set -u
S=${1:?scratch copy of swarm/X59/lane}
cd "$(dirname "$0")/../../.." || exit 1
echo "# X59 referee reruns, $(date -Iseconds), via swarm/sw run X59 (cores 0-7)"
echo
echo "## lane's check.py on a scratch copy of lane/ (sha256 sums match lane/SHA256SUMS.txt)"
(cd "$S" && sha256sum -c SHA256SUMS.txt)
for f in "$S/check.py" swarm/X59/brief/check_statement.py swarm/X59/review/check_flux.py \
         swarm/X59/review/check_geometry.py swarm/X59/review/check_cases.py swarm/X59/review/check_speed.py \
         swarm/X59/review/check_stellsym.py swarm/X59/review/check_shift.py swarm/X59/review/ilaw_families.py; do
  echo; echo "## $(basename "$f")"
  /usr/bin/time -f "[wall %e s, max RSS %M KB, exit %x]" timeout 590 swarm/sw run X59 "$f" 2>&1 | grep -v "since your last sync"
done
