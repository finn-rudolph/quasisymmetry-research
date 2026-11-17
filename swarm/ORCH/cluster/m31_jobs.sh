#!/bin/bash
# Orchestrator: M31's cluster jobs (swarm/M31/cluster/README.md). Run from the repository root through shell_job.sbatch
# with lane M31 (PYTHONPATH includes swarm/M31):  swarm/ORCH/cluster/m31_jobs.sh <LD|H9> <outdir>
# LD: generate the line-D system, Singular lifts A and B in parallel (one core each), exact verification of both, gcd.
# H9: generators for the plane h0 = 0 at stage 9, then msolve -g 2 (MS_EXTRA) on the three inputs at 65521 and 32009.
set -u
J=$1; O=$2; mkdir -p "$O"
case $J in
LD)
  rm -f swarm/M31/cluster/lineD_*_*.terms.txt
  python -B swarm/M31/cluster/lineD_gen.py 2>&1 | sed "s#$PWD/##"
  for t in A B; do ( /usr/bin/time -v Singular -q < swarm/M31/cluster/lineD_$t.sing > "$O/lift_$t.log" 2>&1 ) & done; wait
  for t in A B; do echo "== lift $t"; grep -E "PARAMETER_LIFT_DONE|Elapsed|Maximum resident|rror" "$O/lift_$t.log" | head;
    echo "== verify $t"; python -B swarm/M31/cluster/lineD_verify.py $t 2>&1 | tail -n 5; done
  echo "== gcd"; python -B swarm/M31/cluster/lineD_gcd.py 2>&1 | tail -n 8
  cp swarm/M31/cluster/lineD_*.target.txt "$O/" 2>/dev/null ;;
H9)
  python -B swarm/M31/qexp.py --L 9 --h0=0 --s0 sym --tag i_h0 > "$O/gen_i.log" 2>&1
  python -B swarm/M31/elim_explore.py swarm/M31/runs/i_h0_L9.json --with-a --high-first >> "$O/gen_i.log" 2>&1
  python -B swarm/M31/qexp.py --L 9 --h0=0 --tag iia_h0 > "$O/gen_iia.log" 2>&1
  python -B swarm/M31/elim_explore.py swarm/M31/runs/iia_h0_L9.json >> "$O/gen_iia.log" 2>&1
  for p in 65521 32009; do
    python -B swarm/M31/ms_from_elim.py swarm/M31/runs/i_h0_L9_elimA.txt swarm/M31/runs/H9i_p$p.ms $p 2>&1 | tail -n 1
    python -B swarm/M31/ms_from_elim.py swarm/M31/runs/iia_h0_L9_elim.txt swarm/M31/runs/H9iia_nr2_p$p.ms $p nr2 2>&1 | tail -n 1
    python -B swarm/M31/ms_from_elim.py swarm/M31/runs/iia_h0_L9_elim.txt swarm/M31/runs/H9iia_s1_p$p.ms $p s1v 2>&1 | tail -n 1
    for f in H9i H9iia_nr2 H9iia_s1; do
      echo "== msolve -g 2 on ${f}_p$p"
      /usr/bin/time -v timeout "${MS_TIMEOUT:-20000}" msolve -g 2 -t "${SLURM_CPUS_PER_TASK:-16}" ${MS_EXTRA:-} -f swarm/M31/runs/${f}_p$p.ms \
        -o "$O/${f}_p$p.out" 2>&1 | grep -E "Elapsed|Maximum resident|Exit status"
      echo "== answer"; grep -v '^#' "$O/${f}_p$p.out" | head -c 600; echo
    done
  done ;;
*) echo "unknown job $J"; exit 2 ;;
esac
