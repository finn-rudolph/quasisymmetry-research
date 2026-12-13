#!/usr/bin/env bash
# Run from the repository root. Each calculation goes through swarm/sw.
set -euo pipefail
export SW_THREADS=1
export SW_TIMEOUT=${SW_TIMEOUT:-180}
unset PYTHONOPTIMIZE
lane=swarm/X140
work=$lane/scratch/replay
mkdir -p "$work/brief"
count=0
normalize_transcript() {
    if [[ $1 = pole_check ]]; then
        # Keep the script hash, engine version, dimension, size and basis.
        sed -E 's/; [0-9.]+ s; peak [0-9.]+ GB$//' "$2"
    else
        cat "$2"
    fi
}
replay_x140_check() {
    local script=$1
    shift
    local output=$work/$script.txt
    printf 'Running %s\n' "$script"
    if ! swarm/sw run X140 "$lane/$script.py" "$@" >"$output" 2>&1; then
        tail -c 1000 "$output" >&2
        printf 'INCOMPLETE run of %s\n' "$script" >&2
        exit 3
    fi
    normalize_transcript "$script" "$lane/$script.txt" >"$work/expected"
    normalize_transcript "$script" "$output" >"$work/obtained"
    if ! diff -u "$work/expected" "$work/obtained"; then
        printf 'INCOMPLETE transcript mismatch for %s\n' "$script" >&2
        exit 3
    fi
    printf 'PASS %s\n' "$script"
    count=$((count+1))
}
for name in check_moments rankone_system frenet_audit rod_trace rod_frenet transforms; do
    replay_x140_check "$name"
done
replay_x140_check pole --limit 9 --print-to 3
replay_x140_check pole_check --limit 8 --timeout 150
for name in pole_time pole_tri surface_audit complex_chart chart_edge bounded scale_cubic \
        affine affine_check affine_full affine_solve square_audit high_audit \
        infinite_pole no_sign zero_shear high_time axis_moments rates \
        brief/moment_check brief/moment_check_planar; do
    replay_x140_check "$name"
done
printf 'All %s transcripts reproduced.\n' "$count"
