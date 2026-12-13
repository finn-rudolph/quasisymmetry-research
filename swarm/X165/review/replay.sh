#!/usr/bin/env bash
# Run from the repository root.
set -eu
export SW_THREADS=1 SW_MEM_GB=2 SW_CORES=0-3 PYTHONDONTWRITEBYTECODE=1
src=swarm/X165
old=swarm/X161/review
r=$src/review
tmp=$(mktemp -d "$r/check.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
check_script() {
    local script=$1 out=$2
    /usr/bin/time -f "%e s, %M KiB peak" -o "$tmp/time" swarm/sw run X165 -u "$script" > "$out" || {
        cat "$out"
        exit 3
    }
    printf '%-15s %s' "$(basename "$script")" "$(cat "$tmp/time")"
}
cp "$src"/*.py "$tmp/"
for name in direct modes residue high_spin ordinary norm examples helix
do
    check_script "$tmp/$name.py" "$tmp/$name.txt"
    cmp "$src/$name.txt" "$tmp/$name.txt"
    printf '  identical to X165\n'
done
cp "$old"/disk.py "$tmp/"
for name in test_poles endpoint
do
    sed -e 's/\<T1\>/auxT1/g' -e 's/\<T2\>/auxT2/g' "$old/$name.py" > "$tmp/$name.py"
    check_script "$tmp/$name.py" "$tmp/$name.txt"
    cmp "$old/$name.txt" "$tmp/$name.txt"
    printf '  identical to X161 review with unique auxiliary names\n'
done
for name in curves dimension poles limits minors
do
    check_script "$r/$name.py" "$r/$name.txt"
    test "$(tail -1 "$r/$name.txt")" = PASS
    printf '  PASS\n'
done
