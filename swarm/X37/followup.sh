# Last updated 2026-11-18 22:47 by X37
# Serial follow-ups triggered by the completed diagonal stage-11 first-target probe.
set -eu
lane=swarm/X37
runs=$lane/runs
gen() {
    local tag=$1
    shift
    /usr/bin/time -f 'generator wall %e s; peak %M KiB' env SW_TIMEOUT=1200 swarm/sw run X37 "$lane/generate.py" "$@" --out "$runs/$tag.ms" > "$runs/${tag}_gen.txt" 2>&1
}
probe() {
    SW_TIMEOUT=240 swarm/sw run X37 "$lane/probe.py" "$runs/$1.ms" > "$runs/${1}_probe.txt" 2>&1
}
case "$1" in
    certificate)
        SW_TIMEOUT=120 swarm/sw run X37 "$lane/resultants.py" --level 9 --export "$lane/stage9_equations.json" > "$runs/diag_s9_resultants.txt" 2>&1
        SW_TIMEOUT=130 swarm/sw run X37 "$lane/verify_resultants.py" > "$runs/diag_s9_singular.txt" 2>&1
        ;;
    diag11b)
        gen diag_stage11_32009 --line diag --level 11 --prime 32009
        probe diag_stage11_32009
        ;;
    g6h11|g6r11)
        case $1 in g6h11) form=chart_h;; g6r11) form=ratio_h;; esac
        tag="g6_s11_$form"
        gen "$tag" --line g6 --level 11 --form "$form"
        probe "$tag"
        ;;
    slim|slim11|slim11raw)
        extra=()
        case $1 in slim) src=g6_ratio_h;; slim11) src=g6_s11_ratio_h;; slim11raw) src=g6_s11_ratio_h; extra=(--raw);; esac
        tag="g6_$1"
        SW_TIMEOUT=240 swarm/sw run X37 "$lane/subsystem.py" "$runs/$src.ms" "$runs/$tag.ms" "${extra[@]}" > "$runs/${tag}_gen.txt" 2>&1
        probe "$tag"
        ;;
    g6second)
        p=${2:-65521}
        if [ ! -f "$runs/g6_m27_${p}_L10_s1v.ms" ]; then
            SW_TIMEOUT=900 swarm/sw run X37 "$lane/baseline.py" g6 --prime "$p" > "$runs/g6_m27_${p}_gen.txt" 2>&1
        fi
        tag="g6_second_$p"
        SW_TIMEOUT=180 swarm/sw run X37 "$lane/derived.py" "$runs/g6_m27_${p}_L10_s1v.ms" "$runs/$tag.ms" r2s1 > "$runs/${tag}_gen.txt" 2>&1
        probe "$tag"
        ;;
    plane)
        p=${2:-65521}
        gen "plane_s11_ratio_h_$p" --line plane --level 11 --form ratio_h --prime "$p"
        ;;
    *) exit 2 ;;
esac
