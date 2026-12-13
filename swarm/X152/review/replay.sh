#!/bin/bash
# From the repository root. Reproduce all X152 transcripts, with a copy of the lane code.
set -eu
export SW_CORES=0-3 SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
src=swarm/X152
tmp=$(mktemp -d /tmp/X152-ref.XXXXXXXX)
trap 'rm -rf -- "$tmp"' EXIT
mkdir -p "$tmp/X152/brief"
ln -s "$PWD/swarm/X151" "$tmp/X151"
cp "$src"/*.py "$tmp/X152/"
cp "$src"/brief/pilot.py "$tmp/X152/brief/"
if (( $# == 0 )); then
    set -- check transfer normcubic fastreplay resonance fastcubic recheck clockP \
        algebraic infinity large edge vanish refine slowjet bounded full partners pull mixed \
        signedbounds residues zslow fpoles ftilt hfast hlinear hfree angular real \
        rates balance cones directions vertical signed quadraticChart quadraticSmall quadraticReplay quadraticP satcheck brief/pilot
fi
fail=0
for s in "$@"; do
    args=()
    case "$s" in
        check) args=(--compare) ;;
        quadraticP) args=(11 15 16 1) ;;
    esac
    printf "%s " "$s"
    if /usr/bin/time -f "%e s %M kB" -o "$tmp/time" swarm/sw run X152 -u "$tmp/X152/$s.py" "${args[@]}" > "$tmp/out" 2>"$tmp/err"; then
        cat "$tmp/time"
        if cmp -s "$src/$s.txt" "$tmp/out"; then echo "identical"
        else diff -u "$src/$s.txt" "$tmp/out" || :; fi
    else
        echo FAILED
        tail "$tmp/out" "$tmp/err" "$tmp/time"
        fail=3
    fi
done
exit "$fail"
