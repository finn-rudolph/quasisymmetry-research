#!/bin/bash
# Last updated 2026-11-20 22:25 by the reproduction agent (Claude Opus 5.5)
# Rerun of M59 (theorem.md): (AX0_2)(i) at stage 10 exact over Q for all complex (h, s) with h s != 0.
# From the repository root:  bash swarm/M59/rerun.sh       (work files in swarm/M59/work, git-ignored, several GB)
# Every step is deterministic (seeded); compare the content hashes with runs/manifest.json and runs/*.txt.
# Time on cores 8-11 (2 physical cores): about 4-5 h for the three bivariate certificates, 1-2 h for the rest.
set -e
R=swarm/M59/runs; W=swarm/M59/work; C=swarm/M59/control
RUN() { SW_TIMEOUT=${T:-14400} swarm/sw run M59 "$@" 2>&1 | grep -v '^\[sw\]'; }
mkdir -p $W
# 1. export over Q[h, s] (M53's ax0_q.py, output path only); K57 against M34's ORIGINAL driver at two primes
RUN swarm/M59/ax0_q59.py --stage 10 --M 2 --h sym --s sym --elim 1 --prime 0 --tag m2iq | grep -E 'GUARD|EXPORTED'
cmp <(xz -dc $R/m2iq_L10.json.xz) $W/m2iq_L10.json && echo "export identical to the committed one"
mkdir -p $W/m34run/swarm/M34/runs
for d in swarm/*/; do n=$(basename $d); [ "$n" = M34 ] || [ "$n" = M59 ] || ln -sfn $PWD/swarm/$n $W/m34run/swarm/$n; done
for f in swarm/M34/*.py; do ln -sfn $PWD/$f $W/m34run/$f; done
for p in 65521 32003; do
  RUN $C/run_m34_original.py swarm/M34/ax0_par.py --stage 10 --M 2 --h sym --s sym --sguard 1 --hguard 1 --elim 1 \
      --tests base --prime $p --tag AX0M2i | grep TESTFILE
  RUN swarm/M59/export_check.py $W/m2iq_L10.json $W/m34run/swarm/M34/runs/AX0M2i_p${p}_L10_base.ms | tail -1
done
for pt in "3 2" "-5 7" "3 0"; do set -- $pt        # K57 second engine (M35's adapted variables); (3, 0) must NOT be unit
  RUN $C/run_m34_original.py swarm/M34/ax0_adapted.py --L 10 --M 2 --h0 $1 --s0 $2 --tests base --p 65521 --tag ad59_$1_$2 | grep TESTFILE
  RUN $C/slice_sing.py $W/m34run/swarm/M34/runs/ad59_$1_$2_p65521_L10_base.ms | tail -1
done
# 2. line system, support (Singular lift), structures (compare with the committed ones)
RUN swarm/M59/mkline59.py $W/m2iq_L10.json $W/gen.json 3 2 -7 5
for o in degasc_rev degasc_r1 degasc_r3; do
  RUN swarm/M57/cert_line.py struct $W/gen.json $R/gen.supp.json $W/gen.$o.struct.json --order $o | tail -1
  cmp $W/gen.$o.struct.json $R/gen.$o.struct.json && echo "struct $o identical"
done
# 3. the three bivariate certificates, exact checks, faults
declare -A L=([degasc_rev]=262 [degasc_r1]=256 [degasc_r3]=292)
declare -A NV=([degasc_rev]=320 [degasc_r1]=320 [degasc_r3]=360)
declare -A NH=([degasc_rev]=540 [degasc_r1]=520 [degasc_r3]=590)
declare -A NP=([degasc_rev]=60 [degasc_r1]=64 [degasc_r3]=70)
for o in degasc_rev degasc_r1 degasc_r3; do
  RUN swarm/M59/biv59.py $R/gen.$o.struct.json $W/bp_$o --primes 0:${NP[$o]} --L ${L[$o]} --NV ${NV[$o]} \
      --NH ${NH[$o]} --workers 3 | tail -1
  RUN swarm/M59/recon59.py $R/gen.$o.struct.json $W/bp_$o $W/cert_$o.txt | grep RESULT
  RUN swarm/M59/verify59_flint.py $W/cert_$o.txt | grep RESULT
  SW_MEM_GB=5 RUN swarm/M59/verify59_sing.py $W/cert_$o.txt | grep RESULT   # Singular aborts at the 3 GB default
  for f in N:100000 D:5000 DROP:777777 EXP:1234567 ROW:42; do
    RUN swarm/M59/verify59_flint.py $W/cert_$o.txt --fault $f | grep RESULT || true          # must FAIL
  done
  RUN swarm/M59/verify59_sing.py $W/cert_$o.txt --fault 1000000 | grep RESULT || true         # must FAIL
done
RUN swarm/M59/manifest59.py $W/cert_degasc_rev.txt $W/cert_degasc_r1.txt $W/cert_degasc_r3.txt
# 4. C7: one-parameter certificates on its three components (M53's line tool; lean recon for the large ones)
for c in "l43 0 4 0 3" "l3m4 0 3 0 -4"; do set -- $c; RUN swarm/M59/mkline59.py $W/m2iq_L10.json $W/c7_$1.json $2 $3 $4 $5; done
RUN swarm/M59/mkline59.py $W/m2iq_L10.json $W/c7_q5.json --quintic
V=$W/vals_c7; mkdir -p $V
c7cert() {   # name order N primes
  RUN swarm/M57/cert_line.py series $W/c7_$1.json $R/c7_$1.$2.struct.json $V/$1_$2 --primes 0:$4 --N $3 | tail -1
  RUN swarm/M59/recon_line59.py $W/c7_$1.json $R/c7_$1.$2.struct.json $V/$1_$2 $W/c7_$1.$2.cert.json | tail -1
  RUN swarm/M57/cert_line.py verify $W/c7_$1.json $W/c7_$1.$2.cert.json --control | tail -2
  SW_MEM_GB=5 RUN swarm/M53/verify2_sing.py $W/c7_$1.$2.cert.json --sys $W/c7_$1.json --seconds 7000 | tail -1
}
c7cert l43 degasc_rev 700 120; c7cert l43 rev 900 200
c7cert l3m4 degasc_rev 700 120; c7cert l3m4 rev 900 200
c7cert q5 degasc_rev 2100 200; c7cert q5 degdesc 3300 200
RUN swarm/M57/cert_line.py gcd $W/c7_l43.degasc_rev.cert.json $W/c7_l43.rev.cert.json --guards '0,1' | tail -2
RUN swarm/M57/cert_line.py gcd $W/c7_l3m4.degasc_rev.cert.json $W/c7_l3m4.rev.cert.json --guards '0,1' | tail -2
RUN swarm/M57/cert_line.py gcd $W/c7_q5.degasc_rev.cert.json $W/c7_q5.degdesc.cert.json --guards '0,1;1,0,1;1,0,16' | tail -2
RUN swarm/M59/pointcert59.py $W/pointcert_q5_i.txt | tail -1            # redundant: the non-real points 4t^2+1 = 0
# 5. Lemma C: regression on M57's D's, exact local bounds (two checkers), modular part at three primes
# M57's D_1 (degasc), D_2 (nat) from git: swarm/M57/runs/D_<order>.json.xz, sha256 checked against
# swarm/M57/runs/D_manifest.json, rewritten as D blocks (the format lemmac59.py reads) in $W/m57test
mkdir -p $W/m57test
for o in degasc nat; do
  python3 - $o $W/m57test/D_$o.txt <<'PY'
import sys, json, lzma, hashlib
o, out = sys.argv[1:]
js = lzma.open('swarm/M57/runs/D_%s.json.xz' % o).read()
assert hashlib.sha256(js).hexdigest() == json.load(open('swarm/M57/runs/D_manifest.json'))[o]['json_sha256'], o
D = json.loads(js)['D']
with open(out, 'w') as f:
    f.write('#M59CERT %s\nD %d\n' % (json.dumps({'order': 'm57_' + o}), len(D)))
    f.writelines('%s %s %s\n' % tuple(t) for t in D)
    f.write('END\n')
print('M57 D_%s: %d terms, sha256 = swarm/M57/runs/D_manifest.json -> %s' % (o, len(D), out))
PY
done
RUN swarm/M59/lemmac59.py $W/m57test/D_degasc.txt $W/m57test/D_nat.txt --expect 2425,4368 | tail -1
RUN swarm/M59/lemmac59.py $W/cert_degasc_rev.txt $W/cert_degasc_r1.txt --expect 1755,12018 | tail -1
RUN swarm/M59/lemmac59_check2.py $W/cert_degasc_rev.txt $W/cert_degasc_r1.txt --expect 1755,12018 | tail -1
for P in 2147483647 2147483587 536870909; do
  RUN swarm/M59/closure59.py $W/cert_degasc_rev.txt $W/cert_degasc_r1.txt $W/cert_degasc_r3.txt --prime $P \
      --LB0 1755 --LBinf 12018 | tail -1
done
# 6. K64 finding: no stage-9 exceptional curve (msolve eliminations on two lines), stage 10 the same
RUN swarm/M59/ax0_q59.py --stage 9 --M 2 --h sym --s sym --elim 1 --prime 0 --tag m2iq9 | grep EXPORTED
RUN swarm/M59/mkline59.py $W/m2iq9_L9.json $W/gen9.json 3 2 -7 5
RUN swarm/M59/mkline59.py $W/m2iq9_L9.json $W/gen9b.json -11 3 5 -2
for s in gen9 gen9b gen; do RUN $C/elim9_msolve.py $W/$s.json 2147483587 $W/elim_$s.npz | tail -1; done
RUN $C/drop_probe.py $W/gen.json 2147483587 all | tail -3
