#!/usr/bin/env bash
# Referee of X65: regenerate review/rerun.log (about 3 min on cores 8-11).
cd "$(dirname "$0")/../../.." || exit 1
S=${SCRATCH:-/tmp/x65-review-lanecopy}
rm -rf "$S" && mkdir -p "$S" && cp swarm/X65/lane/* "$S"/
{
  echo "== $(date -Is) commit $(git rev-parse --short HEAD)"
  echo "== sha256 of the scratch copy against lane/SHA256SUMS.txt"; (cd "$S" && sha256sum -c SHA256SUMS.txt)
  for cmd in "$S/check_moments.py" swarm/X65/review/check_moments_indep.py swarm/X65/review/scan_planar.py \
             swarm/X65/review/check_bochner_model.py swarm/X65/review/check_complex_axis.py; do
    echo; echo "== $cmd"
    /usr/bin/time -f "[time] %e s, peak %M KB" env SW_CORES=8-11 SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run X65 $cmd 2>&1
  done
} > swarm/X65/review/rerun.log 2>&1
