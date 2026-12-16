#!/usr/bin/env bash
# Rebuild X209's original modules in a separate tree and verify both hash lists.
# Invoke from the repository root. Keep the patched proofs out of the producer.
set -eu
export SW_MEM_GB=4 SW_THREADS=1
stage_root=lean-pressure/scratch/original
mkdir -p "$stage_root/lean-pressure/QS/Proofs" "$stage_root/lean-pressure/QS/Data"
cp -r lean-pressure/gen "$stage_root/lean-pressure/"
cp lean-pressure/QS/Data/RowLiftBase.lean "$stage_root/lean-pressure/QS/Data/"
run_stage () {
    swarm/sw run X225 -c 'import sys, os, runpy
os.chdir("lean-pressure/scratch/original")
sys.path.insert(0,"lean-pressure/gen")
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name="__main__")' "lean-pressure/gen/quartic_$1.py" "${@:2}"
}
for stage in circle zero flow pole bound rigidity pivots basis
do
    run_stage "$stage"
done
run_stage last 0 --endpoints
(cd "$stage_root"; sha256sum --check --quiet "$OLDPWD/swarm/X209/generated.txt")
echo 'X209 endpoint hashes match'
run_stage last 2
(cd "$stage_root"; sha256sum --check --quiet "$OLDPWD/swarm/X209/candidates.txt")
echo 'X209 split candidate hashes match'
