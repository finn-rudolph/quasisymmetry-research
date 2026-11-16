#!/usr/bin/env bash
# sequential jobs on cores 16-17 (generation with swarm/sw run, msolve from the plain shell)
cd "$(dirname "$0")/../.." || exit 1
log=swarm/M25/runs/queueA.txt
gen() { # mode sym pars prime out extra
  echo "== GEN $*" >> $log
  SW_TIMEOUT=3000 swarm/sw run M25 swarm/M25/cluster/gen_line.py $1 --sym $2 --pars $3 --p $4 --out $5 $6 2>&1 | grep -E 'EXPORTED|conditions:|done in|Error|error|Traceback|Unable' | cut -c1-300 >> $log
}
ms() { # file timeout maxgb
  swarm/M25/msrun.sh $1 16-17 2 $2 $3 >> $log 2>&1
}
for p in 65521 32009; do
  # umbilic line: coordinate planes of the parameter space (a0, g0, s0)
  gen umbilic a0,s0 7,11,13 $p swarm/M25/runs/cl_umb_as_p$p; ms swarm/M25/runs/cl_umb_as_p$p.ms 1500 4
  gen umbilic g0,s0 7,11,13 $p swarm/M25/runs/cl_umb_gs_p$p; ms swarm/M25/runs/cl_umb_gs_p$p.ms 1500 4
  gen umbilic a0,g0 7,11,13 $p swarm/M25/runs/cl_umb_ag_p$p; ms swarm/M25/runs/cl_umb_ag_p$p.ms 1500 4
done
# generic branch, strain symbolic
ms swarm/M25/runs/cl_generic_s0_p65521_L10.ms 5400 5
echo "== QUEUE A DONE" >> $log
