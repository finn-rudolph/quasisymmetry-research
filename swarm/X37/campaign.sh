# Last updated 2026-11-18 21:35 by X37
# Run from the repository root with bash. A single command runs one serial group.
set -eu
lane=swarm/X37
runs=$lane/runs
mkdir -p "$runs"
generate() {
    local tag=$1
    shift
    /usr/bin/time -f 'generator wall %e s; peak %M KiB' env SW_TIMEOUT=1200 swarm/sw run X37 "$lane/generate.py" "$@" --out "$runs/$tag.ms" > "$runs/${tag}_gen.txt" 2>&1
}
probe() {
    local tag=$1
    shift
    SW_TIMEOUT=240 swarm/sw run X37 "$lane/probe.py" "$runs/$tag.ms" "$@" > "$runs/${tag}_probe.txt" 2>&1
}
base() {
    /usr/bin/time -f 'generator wall %e s; peak %M KiB' env SW_TIMEOUT=1200 swarm/sw run X37 "$lane/baseline.py" "$1" --prime "$2" > "$runs/${1}_m27_${2}_gen.txt" 2>&1
}
derive() {
    SW_TIMEOUT=180 swarm/sw run X37 "$lane/derived.py" "$runs/$1.ms" "$runs/$2.ms" "$3" > "$runs/${2}_gen.txt" 2>&1
}

case $1 in
diag-chart|g6-chart)
    line=${1%-chart}
    generate "${line}_chart" --line "$line"
    probe "${line}_chart"
    ;;
m27-g6|m27-diag)
    line=${1#m27-}
    base "$line" 65521
    probe "${line}_m27_65521_L10_nr2"
    ;;
append)
    for prime in 65521 32009; do
        case $prime in 32009) base diag "$prime";; esac
        derive "diag_m27_${prime}_L10_base" "diag_append_${prime}" append
        probe "diag_append_${prime}"
    done
    ;;
stage11)
    generate g6_stage11 --line g6 --level 11
    probe g6_stage11
    ;;
ratio|chart_h|ratio_h)
    generate "g6_$1" --line g6 --form "$1"
    probe "g6_$1"
    ;;
point0)
    for prime in 65521 32009; do
        generate "point0_chart_$prime" --line point0 --prime "$prime"
        probe "point0_chart_$prime"
    done
    ;;
drop)
    derive g6_chart g6_drop drop
    probe g6_drop
    ;;
large)
    for line in point g6; do
        generate "${line}_rab_large" --line "$line" --prime 1073741827
        probe "${line}_rab_large"
        generate "${line}_sat_large" --line "$line" --prime 1073741827 --variant sat
        probe "${line}_sat_large" --sat
    done
    ;;
*) echo "Unknown group: $1" >&2; exit 2 ;;
esac
