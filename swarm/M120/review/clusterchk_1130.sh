#!/bin/bash
# M120 referee, 30 Nov: workstation checks for the cluster results LUCERT19, LUCERT20B, UNIVPURE8, LUPROBE21B.
# (1) raw_m7.json (the input of LUCERT19/20B, LUPROBE21B; not regenerated: sysgen7.py needs 6 GB) against the
#     systems regenerated bit for bit on 29 Nov: groups 2-6 = raw29.json; restricted to b = g and b = -g/4 = the line
#     systems raw_m7_bg.json and raw_m7_b-g4.json (review/restrict_check.py).
# (2) the probe code of LUPROBE21B's checkout 4b278735 (luprobe.py, dixon_abcd.c, maccert.py; extracted with git archive)
#     on a small universal model of the stage-17 system (11 unknowns set to 0), degrees 14 and 15, both parities:
#     the 32-bit blocked elimination (ABCD_S32=1, LUPROBE21B), the 64-bit blocked one (LUCERT20B), the plain loop
#     (ABCD_BLOCK=1; LUCERT19's checkout has only this one), and Singular (univ_probe.py, truncated Groebner basis):
#     dim I_D per parity, K_D as a subspace (review/cmp_forms.py), the pivot columns.
# (3) the real universal stage-17 system at degree 14: ABCD_S32=1 against Singular (dim I_D per parity, K_D).
# Cores 12-15 (M120's block), 1 GB.
cd /home/d92/Code/mhd || exit 2
R=swarm/M120/review; W=swarm/M120/scratch/review/clusterchk; rm -rf $W; mkdir -p $W/code
git archive 4b278735 swarm/M120/lane/luprobe.py swarm/M120/lane/dixon_abcd.c swarm/M120/lane/maccert.py \
    swarm/M120/lane/univ_probe.py swarm/M120/lane/raw_m7.json | tar -x -C $W/code
L=$W/code/swarm/M120/lane
run() { /usr/bin/time -f "  [%e s, peak %M KB]" env SW_MEM_GB=1 SW_TIMEOUT=900 "$@"; }
echo "== (1) raw_m7.json against the regenerated systems"
run swarm/sw run M120 $R/restrict_check.py swarm/M120/lane/raw_m7.json swarm/M120/lane/raw29.json \
    swarm/M120/lane/raw_m7_bg.json:1 swarm/M120/scratch/lane/line2/raw_m7_b-g4.json:-1/4 2>&1 | grep -v "^\[sw\]"
echo "sha256 of raw_m7.json at 4b278735: $(sha256sum < $L/raw_m7.json | cut -c1-64)"
Z=t2j1,t3j1,t4j1,t5j1,t6j1,t7j1,i3,i4,i5,i6,i7
echo "== (2) model: raw_m7.json, univ, --zero $Z"
for D in 14 15; do
  for mode in s32 blk64 plain; do
    case $mode in s32) E="ABCD_S32=1";; blk64) E="ABCD_BLOCK=64";; plain) E="ABCD_BLOCK=1";; esac
    run env $E swarm/sw run M120 $L/luprobe.py univ $D $W/forms_${mode}_D$D.txt --raw $L/raw_m7.json --zero $Z \
        --threads 4 --work $W/w_$mode --cols $W/cols_${mode}_D$D > $W/log_${mode}_D$D.txt 2>&1
    echo "D=$D $mode (exit $?): $(grep -h 'RESULT parity' $W/log_${mode}_D$D.txt | grep 'dim I_D' | sed -E 's/.*(parity [01]): ([0-9]+) monomials.*dim I_D = ([0-9]+).*K_D: dimension ([0-9]+).*/\1: \2 monomials, dim I_D = \3, dim K_D = \4;/' | tr '\n' ' ')"
  done
  run swarm/sw run M120 $L/univ_probe.py $D $W/forms_sing_D$D.txt --raw $L/raw_m7.json --zero $Z --mem 0.9 \
      --timeout 850 > $W/log_sing_D$D.txt 2>&1
  echo "D=$D Singular (exit $?): $(grep -h -E '^(K_D|parity [01]:)' $W/log_sing_D$D.txt | tr '\n' ' ')"
  for mode in blk64 plain; do
    for f in forms_X_D$D.txt cols_X_D${D}_p0.txt cols_X_D${D}_p1.txt; do
      cmp -s $W/${f/X/s32} $W/${f/X/$mode} && echo "  identical: ${f/X/s32} ${f/X/$mode}" || echo "  DIFFERENT: ${f/X/s32} ${f/X/$mode}"
    done
  done
  (cd $W && python3 -I /home/d92/Code/mhd/$R/cmp_forms.py forms_s32_D$D.txt forms_sing_D$D.txt)
  grep -h "monomials mu" $W/log_s32_D$D.txt | cut -c1-160
done
echo "== (3) the real universal stage-17 system (raw_m7.json, nothing set to 0), degree 14"
run env ABCD_S32=1 swarm/sw run M120 $L/luprobe.py univ 14 $W/real_s32_D14.txt --raw $L/raw_m7.json --threads 4 \
    --work $W/w_real > $W/log_real_s32_D14.txt 2>&1
echo "ABCD_S32=1 (exit $?): $(grep -h 'RESULT parity' $W/log_real_s32_D14.txt | grep 'dim I_D' | sed -E 's/.*(parity [01]): ([0-9]+) monomials.*dim I_D = ([0-9]+).*K_D: dimension ([0-9]+).*/\1: \2 monomials, dim I_D = \3, dim K_D = \4;/' | tr '\n' ' ')"
run swarm/sw run M120 $L/univ_probe.py 14 $W/real_sing_D14.txt --raw $L/raw_m7.json --mem 0.9 --timeout 850 \
    > $W/log_real_sing_D14.txt 2>&1
echo "Singular (exit $?): $(grep -h -E '^(K_D|parity [01]:)' $W/log_real_sing_D14.txt | tr '\n' ' ')"
