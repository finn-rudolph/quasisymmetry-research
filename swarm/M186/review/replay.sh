#!/usr/bin/env bash
# Run from the repository root. Keep imported M181 and X155 code at the reviewed revision.
set -euo pipefail
export SW_ULIMIT=1 SW_MEM_GB=2 SW_CORES=0-3 SW_THREADS=1
base=492cb42
parent=swarm/M186/review
work=$(mktemp -d "$parent/copy.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
git diff --exit-code "$base" -- swarm/M181 swarm/X155
git archive "$base:swarm/M186/checks" | tar -x -C "$work"
mkdir "$work/expected"
mv "$work"/*.txt "$work/expected/"
TIMEFORMAT='%3R s'
replay() {
    local name=$1
    shift
    local tag=$name${1:+_p$1}
    printf '%s ' "$tag"
    { time swarm/sw run M186 "$work/$name.py" "$@" > "$work/stdout"; } 2>&1
    if [[ $name == generic2d ]]; then
        # Two lines per seed end with nondeterministic wall times.
        diff -u <(sed -E 's/ \| [0-9]+ s$//' "$work/expected/$tag.txt") \
                <(sed -E 's/ \| [0-9]+ s$//' "$work/$tag.txt")
        printf '%s output identical apart from timing fields\n' "$tag"
    else
        diff -u "$work/expected/$tag.txt" "$work/$tag.txt"
        printf '%s output file identical\n' "$tag"
    fi
}
if [[ ${1-} != series ]]; then
for prog in jc_geometry vblock_minor rows_direct fixed_mode_degrees nine_indep eight_indep nine_variant example_linear shell_family closure_flow; do
    replay "$prog"
done
fi
for prog in generic2d iso2d; do
    for prime in 0 1; do
        replay "$prog" "$prime"
    done
done
