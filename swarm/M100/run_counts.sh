#!/bin/bash
# M100: all count runs of pcounts.py (from the repository root): bash swarm/M100/run_counts.sh [part]
# part A: generic, both primes, all four modes, pressure and vacuum (with --idle); part B: the strata (pressure)
set -u
out=swarm/M100/runs
run() { local tag=$1; shift; swarm/sw run M100 swarm/M100/pcounts.py "$@" > $out/$tag.txt 2>&1; echo "$tag exit $?"; }
part=${1:-A}
if [ "$part" = A ]; then
  for p in 65521 32003; do
    s=1; [ $p = 32003 ] && s=2
    for v in "" "--vac"; do
      vt=${v:+vac}; vt=${vt:-pr}
      run ${vt}_i_gen_$p        $p 12 gen $s $v --idle
      run ${vt}_iia_gen_$p      $p 12 gen $s $v --s0zero --idle
      run ${vt}_chB_gen_$p      $p 12 gen $s $v --s0zero --zero=nr2 --idle
      run ${vt}_iib_gen_$p      $p 12 gen $s $v --n2zero --idle
    done
  done
fi
if [ "$part" = B ]; then
  for st in hh0 g16 g32 g8 c0 p0 l0 g16s; do
    run pr_i_${st}_65521 65521 12 $st 3
  done
  for st in hh0 g16 g32 g8 c0 p0 l0; do
    run pr_iia_${st}_65521 65521 12 $st 3 --s0zero
    run pr_chB_${st}_65521 65521 12 $st 3 --s0zero --zero=nr2
    run pr_iib_${st}_65521 65521 12 $st 3 --n2zero
  done
fi
