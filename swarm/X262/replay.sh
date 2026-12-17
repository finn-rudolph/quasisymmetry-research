#!/usr/bin/env bash
# From the repository root. Add --lean-blocks to check the optional block experiment.
set -euo pipefail
base=4adc7b57ab2e4c10acd3d28a78fa798d68fb5302
mkdir -p lean-pressure/scratch
out=$(mktemp -d lean-pressure/scratch/X262-regen.XXXXXXXX)
echo "Replay in $out"
row=(lean-pressure/gen/rowlift_{cert,laurent}.py swarm/X162/cartesian.py
     swarm/X151/{row_lifts,drop43}.txt)
mkdir -p "$out"/{old,new,regular}/lean-pressure/QS/{Lib,Data}
git archive "$base" -- "${row[@]}" | tar -xf - -C "$out/old"
cp --parents "${row[@]}" "$out/new"
cp --parents "${row[@]}" lean-pressure/gen/{pressure_*,place_projection}.py \
   lean-pressure/QS/Lib/Pressure{Input,Quartic}*.lean \
   lean-pressure/QS/Data/PlaceProjection.lean "$out/regular"

# rowlift_cert.py reads the cwd. Its --route option can remove obsolete
# certificates, so keep each run in a separate tree.
replay() {
    local dir=$1 gen=$2
    shift 2
    swarm/sw run X262 -c '
import os, runpy, sys
os.chdir(sys.argv.pop(1))
sys.path.insert(0, "lean-pressure/gen")
runpy.run_path("lean-pressure/gen/" + sys.argv.pop(1) + ".py", run_name="__main__")
' "$out/$dir" "$gen" "$@" >"$out/$dir/$gen.log"
}

for rev in old new; do
    replay "$rev" rowlift_cert natural C,M,N --emit --route=N:guarded --blocks=64,256,1024
done
replay regular rowlift_cert natural C,M,N --emit
replay regular pressure_input_tables --check --emit
replay regular pressure_quartic_tables --emit
replay regular pressure_quartic_keys --emit
replay regular place_projection
swarm/sw run X262 swarm/X262/compare.py "$out/regular" --blocks "$out/old" "$out/new"
for f in "$out"/regular/lean-pressure/QS/{Data/{RowLift,Pressure}*,Lib/RowLift*}.lean; do
    cmp "$f" "${f#"$out"/regular/}"
done
echo 'Regenerated data and proof wrappers match byte for byte.'

if [[ ${1:-} == --lean-blocks ]]; then
    # Keep the guarded row out of the usual Laurent build.
    d=$out/new/lean-pressure
    cp lean-pressure/{lakefile.toml,lake-manifest.json,lean-toolchain,QS.lean} "$d"
    cp lean-pressure/QS/Lib/Cert{Check,Poly}.lean "$d/QS/Lib"
    mkdir "$d/.lake"
    ln -s "$PWD/lean-pressure/.lake/packages" "$d/.lake/packages"
    export SW_MEM_GB=5 LEAN_NUM_THREADS=1
    lake_at_copy=(swarm/sw lean-pressure X262 lake -d "${d#lean-pressure/}")
    for b in 64 256 1024; do
        "${lake_at_copy[@]}" build QS.Data.RowLiftB"$b"{Chk,Fin}
        {
            echo module
            printf 'import QS.Data.RowLiftB%sChk\nimport QS.Data.RowLiftB%sFin\n\n' "$b" "$b"
            sed -n -E 's/^theorem ([a-z0-9_]+) .*/#print axioms QS.RowLift.\1/p' \
                "$d"/QS/Data/RowLiftB"$b"{Chk,Fin}.lean
        } >"$d/Block$b.lean"
        "${lake_at_copy[@]}" lean "$PWD/$d/Block$b.lean" >"$d/Block$b.log"
        n=$(grep -c '^#print axioms' "$d/Block$b.lean")
        test "$n" = "$(grep -c "^'QS.RowLift.*' depends on axioms: \[propext\]$" "$d/Block$b.log")"
        echo "Length $b passed, $n theorems use only propext."
    done
fi
