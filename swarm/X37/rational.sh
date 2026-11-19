# Last updated 2026-11-18 23:13 by X37
# Reproduce the rational identity check or the bounded first-chart lift.
set -eu
lane=swarm/X37
storage=(--check-only)
case $1 in
  conditional) tag=diag_cond3; args=(--level 10); cap=110;;
  first) tag=g6_s11_first_Q; args=(--first g6 --level 11); cap=90;;
  second-g6) tag=g6_s10_imag_Q; args=(--imag g6 --level 10); cap=100; storage=();;
  second-hzero) tag=hzero_s10_imag_Q; args=(--imag hzero --level 10); cap=100; storage=();;
  second-plane) tag=plane_s10_imag_Q; args=(--imag plane --level 10); cap=100; storage=();;
  *) exit 2;;
esac
log=$lane/runs/${tag}_lift.txt
if /usr/bin/time -f 'whole run %e s, peak %M KiB' env SW_TIMEOUT=$((cap+160)) swarm/sw run X37 "$lane/lift.py" --name "$tag" "${args[@]}" "${storage[@]}" --seconds "$cap" > "$log" 2>&1; then
    if [ -f "$lane/runs/$tag.certificate.json.xz" ]; then
        SW_TIMEOUT=120 swarm/sw run X37 "$lane/lift.py" --name "$tag" --verify > "$lane/runs/${tag}_verify.txt"
    fi
    exit 0
fi
# A solver timeout is a recorded negative experiment. Generation or verification errors stop the replay.
rg -q "^NO ANSWER: Singular exceeded $cap s\." "$log"
