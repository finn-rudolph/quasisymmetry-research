#!/bin/bash
# Orchestrator: M34's (AX0) jobs (swarm/M34/cluster/README.md): generate with swarm/M34/ax0_par.py, then msolve -g 2 on
# each target file. Run from the repository root through shell_job.sbatch (conda env qs, msolve on PATH), e.g.
#   swarm/ORCH/cluster/m34_ax0_job.sh <prime> <AX0P2|AX0P1|AX0M2|AX0M2i|AX0P2s10|AX0P1s10> <outdir>
# AX0P2s10 / AX0P1s10 (orchestrator, 17 Nov): the simple-zero statements at stage 10, because AX0P2 at stage 9 is NOT
# [1] with h symbolic (target ay mod 32003: zero-dimensional, 1554 solutions at isolated h; see JOBS.md 17 Nov 17:05).
# MS_EXTRA (e.g. "-m 2000") is passed to msolve; MS_TIMEOUT (s) per target, default 20000.
set -u
P=$1; J=$2; O=$3; mkdir -p "$O"
case $J in
  AX0P2)  args="--stage 9 --h sym --s 0 --elim 1"; tests="base,ay,az,s1,uy3,uz3"; targets="ay az s1 uy3 uz3"; L=9 ;;
  AX0P1)  args="--stage 9 --h sym --s sym --sguard 1 --hguard 1 --elim 1"; tests="base"; targets="base"; L=9 ;;
  AX0M2)  args="--stage 10 --M 2 --h sym --s 0 --elim 1"; tests="ay,az,s1,s2,s3,uy3,uy4,uy5,uz3,uz4,uz5"
          targets="ay az s1 s2 s3 uy3 uy4 uy5 uz3 uz4 uz5"; L=10 ;;
  AX0P2s10) args="--stage 10 --h sym --s 0 --elim 1"; tests="ay,az,s1,uy3,uz3"; targets="ay az s1 uy3 uz3"; L=10 ;;
  AX0P1s10) args="--stage 10 --h sym --s sym --sguard 1 --hguard 1 --elim 1"; tests="base"; targets="base"; L=10 ;;
  AX0M2i) args="--stage 10 --M 2 --h sym --s sym --sguard 1 --hguard 1 --elim 1"; tests="base"; targets="base"; L=10 ;;
  *) echo "unknown job $J"; exit 2 ;;
esac
T="$J"
/usr/bin/time -v python -B swarm/M34/ax0_par.py $args --tests "$tests" --prime "$P" --tag "$T" > "$O/gen.log" 2>&1
grep -E -i "guard|EXPORTED|Elapsed|Maximum resident|error" "$O/gen.log" | sed "s#$PWD/##" | cut -c1-600
for t in $targets; do
  f="swarm/M34/runs/${J}_p${P}_L${L}_${t}.ms"
  [ -f "$f" ] || { echo "missing $f"; ls swarm/M34/runs | grep "^${J}_p${P}" | head; continue; }
  echo "== msolve -g 2 on $f"
  /usr/bin/time -v timeout "${MS_TIMEOUT:-20000}" msolve -g 2 -t "${SLURM_CPUS_PER_TASK:-16}" ${MS_EXTRA:-} -f "$f" \
      -o "$O/$(basename "$f").out" 2>&1 | grep -E "Elapsed|Maximum resident|Exit status"
  echo "== $t answer (head)"; grep -v '^#' "$O/$(basename "$f").out" | head -c 1500; echo
done
