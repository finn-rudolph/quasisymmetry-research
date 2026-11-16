#!/usr/bin/env bash
# Run only after the lane parent grants the sole heavy-computation slot.
# All Python invocations go through the swarm launcher; each solve has a
# two-second internal limit and a five-second launcher limit. The batch
# voluntarily stops before its30-second total wall budget is exhausted.
set -u
resume_mode_started=$SECONDS
resume_probe() {
  local resume_probe_source="$1"
  local resume_probe_prime="$2"
  local resume_probe_prefix="$3"
  if (( SECONDS-resume_mode_started >= 25 )); then
    printf 'BATCH_BOUND_REACHED %s\n' "$resume_probe_prefix"
    return 90
  fi
  SW_TIMEOUT=5 PYTHONDONTWRITEBYTECODE=1 swarm/sw run X30 swarm/X30/solve_local.py \
    "$resume_probe_source" --seconds 2 --prime "$resume_probe_prime" \
    --prefix "$resume_probe_prefix" > "${resume_probe_prefix}_driver.txt" 2>&1
  local resume_probe_rc=$?
  printf 'PROBE_DRIVER_RC %s %s\n' "$resume_probe_prefix" "$resume_probe_rc"
  if (( resume_probe_rc == 0 )) && ! rg -q '"rc": 0,' "${resume_probe_prefix}.status.json"; then
    printf 'SOLVER_FAILURE_OR_BOUND_STOP %s\n' "$resume_probe_prefix"
    return 91
  fi
  return "$resume_probe_rc"
}
for resume_probe_mode in 3 4; do
  resume_probe "swarm/X30/runs/resume_modes_eta1_n${resume_probe_mode}_h.ms" 65521 \
    "swarm/X30/runs/resume_modes_eta1_n${resume_probe_mode}_probe_p65521" || exit $?
done
for resume_probe_mode in 3 4; do
  for resume_probe_branch in 0 1; do
    for resume_probe_prime in 32003 65521; do
      resume_probe "swarm/X30/runs/resume_modes_eta1_n${resume_probe_mode}_w${resume_probe_branch}.ms" "$resume_probe_prime" \
        "swarm/X30/runs/resume_modes_eta1_n${resume_probe_mode}_w${resume_probe_branch}_probe_p${resume_probe_prime}" || exit $?
    done
  done
done
printf 'BATCH_FINISHED_SECONDS %s\n' "$((SECONDS-resume_mode_started))"
