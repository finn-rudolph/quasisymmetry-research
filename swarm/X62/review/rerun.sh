#!/usr/bin/env bash
# X62 referee reruns. Usage (from the repository root):
#   swarm/X62/review/rerun.sh <scratch copy of swarm/X62/lane>  > swarm/X62/review/rerun.log
# Every Python process runs pinned to cores 0-7 with a 3 GB cgroup cap (systemd-run in swarm.slice), like swarm/sw run;
# Singular is started by qslib.singular.run with cores "0-7".
set -u
S=${1:?scratch copy of swarm/X62/lane}
cd "$(dirname "$0")/../../.." || exit 1
ROOT=$(pwd)
run() {
  local unit="ref-X62-$$-$RANDOM"
  /usr/bin/time -f "[wall %e s, max RSS %M KB, exit %x]" \
    systemd-run --user --scope --quiet --slice=swarm.slice --unit="$unit" -p MemoryMax=3G -p MemorySwapMax=0 \
    env PYTHONPATH="$ROOT" PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=8 taskset -c 0-7 timeout 900 "$ROOT/.venv/bin/python" "$@" 2>&1
  systemctl --user stop "$unit.scope" 2>/dev/null || true
}
echo "# X62 referee reruns, $(date -Iseconds), cores 0-7, 3 GB cap"
echo
echo "## lane check.py on a scratch copy of lane/ (sha256 sums must match lane/SHA256SUMS.txt)"
(cd "$S" && sha256sum -c SHA256SUMS.txt)
(cd "$S" && run check.py)
for f in check_reduced.py check_families.py check_weights.py; do
  echo; echo "## review/$f"; (cd swarm/X62/review && run "$f")
done
echo; echo "## review/elimination_ext.py (REVIEW_2's fibre and invariance test at the loci X62 treats separately)"
for args in "11 3 helixdec 32003" "12 3 kconst 32003 inv" "13 3 neq1 32003 inv" "14 3 triple 32003 inv" \
            "15 3 kconst 1000003 inv" "16 3 neq1 1000003 inv"; do
  echo; echo "## review/elimination_ext.py $args"; run swarm/X62/review/elimination_ext.py $args
done
