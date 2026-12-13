#!/bin/bash
# From repository root. Compare every generated transcript on a fresh copy.
set -eu
src=swarm/X159
work=$(mktemp -d "$src/review/copy.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
cp "$src"/*.py "$work/"
sed "s|^lane=swarm/X159$|lane=$work|" "$src/verify.sh" > "$work/check.sh"
export SW_CORES=8-11 SW_MEM_GB=2 SW_THREADS=1
start=$SECONDS
bash "$work/check.sh" > "$work/verify.txt" || { tail -30 "$work/verify.txt"; exit 3; }
echo "Driver completed in $((SECONDS-start)) s"
for file in "$work"/*.txt; do
    name=${file##*/}
    if [[ "$name" == hfcert.txt ]]; then
        strip_clock() { sed -E 's/^[0-9]+\.[0-9]+ (system|prime|rational solve|verified)/\1/' "$1"; }
        diff -u <(strip_clock "$src/$name") <(strip_clock "$file") || exit 3
        echo "identical $name excluding elapsed seconds"
    else
        diff -u "$src/$name" "$file" || exit 3
        echo "identical $name"
    fi
done
for script in upper brief/normal; do
    name=${script##*/}
    cp "$src/$script.py" "$work/$name.py"
    swarm/sw run X159 "$work/$name.py" > "$work/$name.txt"
    diff -u "$src/$script.txt" "$work/$name.txt"
    echo "identical $script.txt"
done
echo "All checks finished in $((SECONDS-start)) s"
