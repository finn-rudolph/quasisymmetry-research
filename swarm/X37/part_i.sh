# Last updated 2026-11-18 22:57 by X37
# A bounded two-parameter generator benchmark in the native M25 variables.
set -u
lane=swarm/X37
runs=$lane/runs
log=$runs/i_g6_hs_gen.txt
/usr/bin/time -f 'generator wall %e s, peak %M KiB, exit %x' env SW_TIMEOUT=300 swarm/sw run X37 "$lane/part_i.py" > "$log" 2>&1
rc=$?
if [ "$rc" -eq 0 ]; then
    SW_TIMEOUT=240 swarm/sw run X37 "$lane/probe.py" "$runs/i_g6_hs_L10.ms" > "$runs/i_g6_hs_L10_probe.txt" 2>&1
else
    echo "No stage-10 solver input, generator exit $rc." >> "$log"
fi
