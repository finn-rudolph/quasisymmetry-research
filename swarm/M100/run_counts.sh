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
if [ "$part" = C ]; then      # stages 13-14 (closed formulas out of sample)
  run pr_i_gen_L14_65521   65521 14 gen 4
  run pr_iia_gen_L14_65521 65521 14 gen 4 --s0zero
  run vac_i_gen_L14_65521  65521 14 gen 4 --vac
  run vac_iia_gen_L14_65521 65521 14 gen 4 --vac --s0zero
fi
if [ "$part" = D ]; then      # levels <= 8 only (cheaper generators); vacuum h0 = 0 against the records; combined strata
  run pr_i_gen_lev8_L14_65521   65521 14 gen 5 --maxlevel=8
  run pr_iia_gen_lev8_L14_65521 65521 14 gen 5 --s0zero --maxlevel=8
  run pr_i_gen_lev6_L14_65521   65521 14 gen 5 --maxlevel=6
  run vac_i_hh0_65521   65521 12 hh0 5 --vac
  run vac_iia_hh0_65521 65521 12 hh0 5 --vac --s0zero
  run vac_iib_hh0_65521 65521 12 hh0 5 --vac --n2zero
  run vac_iia_g8_65521  65521 12 g8 5 --vac --s0zero
  run pr_i_hh0+c0_65521  65521 12 hh0+c0 5
  run pr_iia_hh0+c0_65521 65521 12 hh0+c0 5 --s0zero
fi
if [ "$part" = E ]; then      # strata given by mixed forms, rerun after the point_on fix (14:5x; old logs in runs/old_offstratum)
  for st in g16 g32 g8 l0 g16s; do
    run pr_i_${st}_65521 65521 12 $st 3
  done
  for st in g16 g32 g8 l0; do
    run pr_iia_${st}_65521 65521 12 $st 3 --s0zero
    run pr_chB_${st}_65521 65521 12 $st 3 --s0zero --zero=nr2
    run pr_iib_${st}_65521 65521 12 $st 3 --n2zero
  done
  run pr_iib_s1zero_g32_65521 65521 12 g32 3 --n2zero --zero=s1
  run pr_i_hh0+g16s_65521 65521 12 hh0+g16s 5
  run vac_iib_g16_65521 65521 12 g16 5 --vac --n2zero
  run vac_iia_g8_65521  65521 12 g8 5 --vac --s0zero
  run vac_i_g16_65521   65521 12 g16 5 --vac
fi
