#!/usr/bin/env bash
# Run from the repo root. Never write to the original lane's runs/.
set -euo pipefail
export SW_MEM_GB=1 SW_CORES=4-7 SW_THREADS=1
here=swarm/M178/review
base=$(mktemp -d "$here/copy.XXXXXX")
trap 'rm -rf -- "$base"' EXIT
lane=$base/swarm/M178
mkdir -p "$lane"
cp swarm/M178/*.py "$lane/"
cp -r swarm/M178/brief "$lane/"
ln -s "$PWD/swarm/X31" "$base/swarm/X31"
function run_m178_replay() {
    echo "swarm/sw run M178 ${*//"$base"/COPY}"
    /usr/bin/time -f 'time %e s, peak %M KiB, exit %x' swarm/sw run M178 "$@" 2>&1
}
run_m178_replay -c 'import sys,numpy,scipy,mpmath,pytest; print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__,pytest.__version__)'
run_m178_replay -m pytest -p no:cacheprovider -q "$lane/test_closure.py"
for part in brief/pilot example projection_probe jacobian_rank x31_axes precision gray_zone; do
    run_m178_replay "$lane/$part.py"
done
echo 'Replay complete'
