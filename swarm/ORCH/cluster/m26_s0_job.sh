#!/bin/bash
# Orchestrator: M26's cluster ASK (swarm/M26/cluster/README.md): the finite statement (S0) at stage 9 with (a, h, omega)
# free. J1: no guards except a != 0, elimination to the parameters (msolve -e n -g 2); J2: with the guard 4h^2 + 1 != 0
# (expected [1]). Run from the repository root (conda env qs, msolve on PATH), e.g. through shell_job.sbatch:
#   swarm/ORCH/cluster/m26_s0_job.sh <prime> <J1|J2> <outdir>
set -u
P=$1; J=$2; O=$3; mkdir -p "$O"
extra=""; [ "$J" = J2 ] && extra="--cguard"
python -B swarm/M26/audit/s0_param.py --pars 1,1,1,1,-1 --free a,h,omega --prime "$P" --quiet --nopseudo $extra \
    --export "$O" | tee "$O/gen.log"
grep '^EXPORTED' "$O/gen.log" | while read -r _ f rest; do
  e=""; [ "$J" = J1 ] && e="-e ${rest##*-e }"
  echo "== msolve $e -g 2 on $f"
  /usr/bin/time -v timeout "${MS_TIMEOUT:-39000}" msolve $e -g 2 -t "${SLURM_CPUS_PER_TASK:-16}" -f "$f" -o "$f.out" 2>&1 \
      | grep -E "Elapsed|Maximum resident|Command exited"
  echo "== $f.out (head)"; head -c 4000 "$f.out"; echo
done
