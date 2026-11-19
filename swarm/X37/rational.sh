# Last updated 2026-11-18 22:52 by X37
# Reproduce the rational identity check or the bounded first-chart lift.
set -eu
lane=swarm/X37
case $1 in
  conditional) tag=diag_cond3; args=(--level 10); cap=110;;
  first) tag=g6_s11_first_Q; args=(--first g6 --level 11); cap=90;;
  *) exit 2;;
esac
log=$lane/runs/${tag}_lift.txt
if /usr/bin/time -f 'whole run %e s, peak %M KiB' env SW_TIMEOUT=$((cap+160)) swarm/sw run X37 "$lane/lift.py" --name "$tag" "${args[@]}" --check-only --seconds "$cap" > "$log" 2>&1; then
    exit 0
fi
# A solver timeout is a recorded negative experiment. Generation or verification errors stop the replay.
rg -q "^NO ANSWER: Singular exceeded $cap s\." "$log"
