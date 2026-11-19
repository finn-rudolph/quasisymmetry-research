#!/bin/bash
# Last updated 2026-11-19 18:20 by M59
# Rerun of M59 (theorem.md): (AX0_2)(i) at stage 10 exact over Q for all (h, s) with h s != 0.
# From the repository root:  bash swarm/M59/rerun.sh       (work files in swarm/M59/work, git-ignored, several GB)
# Every step is deterministic (seeded); compare the content hashes with runs/manifest.json and runs/*.txt.
# Time: the three bivariate certificates take about 3-4 h on 4 hyperthreads (3 workers); the rest about 1-2 h.
set -e
R=swarm/M59/runs; W=swarm/M59/work; C=swarm/M59/control
RUN() { SW_TIMEOUT=${T:-14400} swarm/sw run M59 "$@" 2>&1 | grep -v '^\[sw\]'; }
mkdir -p $W
# 1. export over Q[h, s] (M53's ax0_q.py, output path only) and its K57 check against M34's driver at two primes
RUN swarm/M59/ax0_q59.py --stage 10 --M 2 --h sym --s sym --elim 1 --prime 0 --tag m2iq | grep -E 'GUARD|EXPORTED'
cmp <(xz -dc $R/m2iq_L10.json.xz) $W/m2iq_L10.json && echo "export identical to the committed one"
for p in 65521 32003; do
  RUN $C/run_m34_original.py swarm/M34/ax0_par.py --stage 10 --M 2 --h sym --s sym --sguard 1 --hguard 1 --elim 1 \
      --tests base --prime $p --tag AX0M2i | grep TESTFILE
  RUN swarm/M59/export_check.py $W/m2iq_L10.json $W/m34run/swarm/M34/runs/AX0M2i_p${p}_L10_base.ms | tail -1
done
# 2. line system, support (Singular lift), structures
RUN swarm/M59/mkline59.py $W/m2iq_L10.json $W/gen.json 3 2 -7 5
for o in degasc_rev degasc_r1 degasc_r3; do
  RUN swarm/M57/cert_line.py struct $W/gen.json $R/gen.supp.json $W/gen.$o.struct.json --order $o | tail -1
  cmp $W/gen.$o.struct.json $R/gen.$o.struct.json && echo "struct $o identical"
done
# 3. the three bivariate certificates, exact checks, faults
declare -A L=([degasc_rev]=262 [degasc_r1]=256 [degasc_r3]=292)
declare -A NV=([degasc_rev]=320 [degasc_r1]=320 [degasc_r3]=360)
declare -A NH=([degasc_rev]=540 [degasc_r1]=520 [degasc_r3]=590)
declare -A NP=([degasc_rev]=60 [degasc_r1]=60 [degasc_r3]=60)
for o in degasc_rev degasc_r1 degasc_r3; do
  RUN swarm/M59/biv59.py $R/gen.$o.struct.json $W/bp_$o --primes 0:${NP[$o]} --L ${L[$o]} --NV ${NV[$o]} \
      --NH ${NH[$o]} --workers 3 | tail -1
  RUN swarm/M59/recon59.py $R/gen.$o.struct.json $W/bp_$o $W/cert_$o.txt | grep RESULT
  RUN swarm/M59/verify59_flint.py $W/cert_$o.txt | grep RESULT
  RUN swarm/M59/verify59_sing.py $W/cert_$o.txt | grep RESULT
  RUN swarm/M59/verify59_flint.py $W/cert_$o.txt --fault N:100000 | grep RESULT || true     # must FAIL
  RUN swarm/M59/verify59_sing.py $W/cert_$o.txt --fault 200000 | grep RESULT || true       # must FAIL
done
RUN swarm/M59/manifest59.py $W/cert_degasc_rev.txt $W/cert_degasc_r1.txt $W/cert_degasc_r3.txt
# 4. C7: one-parameter certificates on its three components (M53's line tool)
for c in "l43 0 4 0 3" "l3m4 0 3 0 -4"; do set -- $c; RUN swarm/M59/mkline59.py $W/m2iq_L10.json $W/c7_$1.json $2 $3 $4 $5; done
RUN swarm/M59/mkline59.py $W/m2iq_L10.json $W/c7_q5.json --quintic
bash swarm/M59/c7_line.sh l43 900 200 '0,1' degasc_rev rev
bash swarm/M59/c7_line.sh l3m4 900 200 '0,1' degasc_rev rev
bash swarm/M59/c7_line.sh q5 3300 200 '0,1;1,0,1;1,0,16' degasc_rev degdesc
# 5. Lemma C: exact local bounds (two checkers), modular part at three primes
RUN swarm/M59/lemmac59.py $W/cert_degasc_rev.txt $W/cert_degasc_r1.txt --expect 1755,12018 | tail -2
RUN swarm/M59/lemmac59_check2.py $W/cert_degasc_rev.txt $W/cert_degasc_r1.txt --expect 1755,12018 | tail -2
for P in 2147483647 2147483587 536870909; do
  RUN swarm/M59/closure59.py $W/cert_degasc_rev.txt $W/cert_degasc_r1.txt $W/cert_degasc_r3.txt --prime $P \
      --LB0 1755 --LBinf 12018 | tail -1
done
# 6. controls: K57 second engine (M35's adapted variables through M34's ax0_adapted.py) at two points; K64
for pt in "3 2" "-5 7"; do set -- $pt
  RUN $C/run_m34_original.py swarm/M34/ax0_adapted.py --L 10 --M 2 --h0 $1 --s0 $2 --tests base --p 65521 --tag ad59_$1_$2 | grep TESTFILE
  RUN $C/slice_sing.py $W/m34run/swarm/M34/runs/ad59_$1_$2_p65521_L10_base.ms | tail -1
done
RUN swarm/M59/ax0_q59.py --stage 9 --M 2 --h sym --s sym --elim 1 --prime 0 --tag m2iq9 | grep EXPORTED
RUN swarm/M59/mkline59.py $W/m2iq9_L9.json $W/gen9.json 3 2 -7 5
RUN swarm/M59/biv59.py $C/gen9.degasc_rev.struct.json $W/bp9 --plane $W/m2iq9_L9.json --Donly --primes 2:3 --L 640 --NV 800 --NH 1300 | tail -1
RUN $C/elim_line.py $W/gen9.json 2147483587 $W/elim9_gen.npz --seconds 7200
RUN $C/k64_59.py $W/bp9/bp_2147483587.npz $W/elim9_gen.npz $W/bp_degasc_rev/bp_2147483587.npz \
    $W/bp_degasc_r1/bp_2147483587.npz $W/bp_degasc_r3/bp_2147483587.npz
