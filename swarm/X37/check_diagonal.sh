# Last updated 2026-11-18 22:12 by X37
# Independent M27 checks of conditional diagonal statements. At stage 9 both appended jets are hypotheses.
set -eu
lane=swarm/X37
runs=$lane/runs
level=$1
kind=$2
for p in 65521 32009; do
    src="$runs/diag_m27_${p}_L${level}_base.ms"
    if [ ! -f "$src" ]; then
        SW_TIMEOUT=360 swarm/sw run X37 "$lane/baseline.py" diag --prime "$p" --level "$level" > "$runs/diag_m27_${p}_s${level}_gen.txt" 2>&1
    fi
    tag="diag_s${level}_${kind}_$p"
    SW_TIMEOUT=90 swarm/sw run X37 "$lane/derived.py" "$src" "$runs/$tag.ms" "$kind" > "$runs/${tag}_gen.txt" 2>&1
    SW_TIMEOUT=240 swarm/sw run X37 "$lane/probe.py" "$runs/$tag.ms" > "$runs/${tag}_probe.txt" 2>&1
done
