#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py="${R4_PYTHON:-$HOME/Code/lanes/.venv/bin/python}"
run() {
    local cores="$1"
    shift
    taskset -c "$cores" "$py" "$@"
}
proof() {
    run 7 export_r4.py
    run 7 verify_r4.py --k 14
    run 7 verify_r4.py --killing --k 14
    run 7 verify_r4.py --prime 13 --k 8
    run 7 verify_r4.py --prime 17 --k 10
    run 7 killing_family.py
    run 7 killing_r4.py
    run 7 height_r4.py
    run 7 universal_r4.py
    run 7 all_w_r4.py
    run 7 curvature_exact.py
    run 7 curvature_r4.py --k 5 --mib 450 --seconds 150
    run 7 hexagon_r4.py --killing --k 9 --build-only
}
slices() {
    run 3 slice_r4.py --free uj --k 3 --control --lengths 11,0
    run 2 slice_r4.py --free uvj --k 4 --control --lengths 69,0
    run 4 slice_r4.py --free uvj --k 4 --control --killing --lengths 69,1
    run 1 slice_r4.py --free auvj --k 5 --control --lengths 654,0
    run 2-6 torus_r4.py --fixed-delta --k 8 --mib 3100 --threads 5 --seconds 520 --la 1 --require-unit
}
census() {
    run 7 rational_r4.py --prime 13 --k 8 --delta all
    run 0 rational_r4.py --prime 17 --k 10 --delta all
}
measure() {
    run 0 r4_mod.py --mode raw --k 14
    run 1 r4_mod.py --mode quotient --k 14
}
stress() {
    run 0 slice_r4.py --free acduvj --k 7 --seconds 360 --mib 1800
    run 0-5 ratio_r4.py --k 10 --order acduvjt --la 1 --threads 6 --mib 4900 --seconds 800
    run 0-5 hexagon_r4.py --k 9 --threads 6 --mib 4900 --seconds 680
}
case "${1:-all}" in
    all) proof; slices; census ;;
    proof|slices|census|measure|stress) "$1" ;;
    *) echo "usage: bash check.sh [all|proof|slices|census|measure|stress]" >&2; exit 2 ;;
esac
