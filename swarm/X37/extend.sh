# Last updated 2026-11-18 22:40 by X37
# Repeat the convergence-signalling stage-11 charts under declared extended caps.
set -eu
lane=swarm/X37
runs=$lane/runs
form=${1:-chart_h}
case $form in chart_h) cap=720;; ratio_h) cap=480;; *) exit 2;; esac
tag="g6_s11_${form}_long"
SW_TIMEOUT=$((cap+70)) swarm/sw run X37 "$lane/probe.py" "$runs/g6_s11_$form.ms" --tag "$tag" --seconds "$cap" > "$runs/${tag}_probe.txt" 2>&1
