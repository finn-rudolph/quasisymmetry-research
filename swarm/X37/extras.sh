# Last updated 2026-11-18 22:23 by X37
# Additional isolated controls. Run exactly one group at a time from the root.
set -eu
lane=swarm/X37
runs=$lane/runs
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
case "$1" in
    diag-stage11)
        generate diag_stage11 --line diag --level 11
        probe diag_stage11
        ;;
    dilation)
        SW_TIMEOUT=180 swarm/sw run X37 "$lane/dilation.py" "$runs/diag_chart.ms" "$runs/diag_dilation.ms" > "$runs/diag_dilation_gen.txt"
        probe diag_dilation
        ;;
    m27-saturation)
        prime=2147483629
        input="$runs/diag_m27_${prime}_L10_nr2.ms"
        if [ ! -f "$input" ]; then
            /usr/bin/time -f 'generator wall %e s; peak %M KiB' env SW_TIMEOUT=1200 swarm/sw run X37 "$lane/baseline.py" diag --prime "$prime" > "$runs/diag_m27_${prime}_gen.txt" 2>&1
        fi
        for form in joinrab fullsat; do
            tag="diag_${form}_large"
            SW_TIMEOUT=180 swarm/sw run X37 "$lane/derived.py" "$input" "$runs/$tag.ms" "$form" > "$runs/${tag}_gen.txt" 2>&1
            if [ "$form" = fullsat ]; then probe "$tag" --sat; else probe "$tag"; fi
        done
        ;;
    reconstruct)
        SW_TIMEOUT=240 swarm/sw run X37 "$lane/check_chart.py" > "$runs/reconstruction.txt" 2>&1
        ;;
    *) echo "Unknown group $1" >&2; exit 2 ;;
esac
