# Last updated 2026-11-18 23:09 by X37
# On r2=0, compute the normalized y2 target, with the stage-5 guard.
set -eu
lane=swarm/X37
runs=$lane/runs
line=$1
p=$2
case $line in g6|plane) form=imag_h;; point0|hzero) form=imag;; *) exit 2;; esac
tag="${line}_s10_imag_$p"
/usr/bin/time -f 'generator wall %e s, peak %M KiB' env SW_TIMEOUT=240 swarm/sw run X37 "$lane/generate.py" --line "$line" --level 10 --form "$form" --prime "$p" --out "$runs/$tag.ms" > "$runs/${tag}_gen.txt" 2>&1
SW_TIMEOUT=240 swarm/sw run X37 "$lane/probe.py" "$runs/$tag.ms" > "$runs/${tag}_probe.txt" 2>&1
