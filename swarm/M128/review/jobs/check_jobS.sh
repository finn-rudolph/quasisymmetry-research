#!/bin/bash
# Referee of the M128 Job S cluster result (2 Dec): checks jobs 31335058 (stage 1) and 31335059/31335060 (stage 2,
# seed 7, quotient chart, primes 65537 and 65521) on the workstation, from the committed logs only.
#
#   bash swarm/M128/review/jobs/check_jobS.sh WORKDIR [CORES]      (repository root; WORKDIR: a scratch directory)
#
# 1. Extracts the pinned commit 41d2b5a (git archive: generator, r4_mod, qslib) into WORKDIR/tree and regenerates the
#    seed-7 quotient-chart inputs at both primes; compares each sha256 with cluster/SHA256SUMS.txt and the two rab
#    hashes with the ones msolve_ckpt.sbatch logged on the cluster.
# 2. Runs the exact controls (kill, ctl: -g 2 -l 2) with the workstation's admitted build and compares their bases
#    with the heads the stage-1 log printed (cluster build v3).
# 3. Writes the two rab answers from the stage-2 logs (their non-comment content, which the driver prints, under
#    msolve's -g 1 header) and runs swarm/M128/readout.py on them with the local controls.
# Exit 0 only if every comparison holds and the read-out ends with ALL KILLING; 1 otherwise.
set -u
W=${1:?usage: check_jobS.sh WORKDIR [CORES]}; C=${2:-16-19}
ROOT=$(git rev-parse --show-toplevel); cd "$ROOT" || exit 64
L=rounds/R14/cluster_out/M128_JOBS
mkdir -p "$W/tree" "$W/in" "$W/ans"
git archive 41d2b5a swarm/M128 swarm/X64/lane qslib | tar -x -C "$W/tree"
bad=0
for p in 65537 65521; do
  SW_CORES=$C SW_MEM_GB=2 swarm/sw run M128 "$W/tree/swarm/M128/gen_jobS.py" --seed 7 --p $p --K 12 --gw 4 \
      --chart xbz --kinds rab,main,ctl,kill --out "$W/in" 2>&1 | grep -E '^(M128|symmetric|target coeff|wrote)' \
      | sed "s#$W#WORKDIR#g"
done
echo "== 1. sha256: regenerated vs SHA256SUMS.txt vs the stage-2 driver log"
for p in 65537 65521; do
  j=$([ $p = 65537 ] && echo 31335059 || echo 31335060)
  for k in rab main ctl kill; do
    f=s7_p${p}_K12_xbz_g4_$k.ms
    h=$(sha256sum "$W/in/$f" | cut -c1-64); e=$(grep " $f\$" swarm/M128/cluster/SHA256SUMS.txt | cut -c1-64)
    if [ "$h" = "$e" ]; then line="$f $h SHA256SUMS: same"; else line="$f $h SHA256SUMS: DIFFERENT"; bad=1; fi
    if [ $k = rab ]; then
      c=$(grep -oE '^[0-9a-f]{64}  \.\./out/M128/JOBS/in/'"$f" $L/ans_$j.txt | cut -c1-64)
      if [ "$h" = "$c" ]; then line="$line; cluster log (job $j): same"
      else line="$line; cluster log (job $j): DIFFERENT"; bad=1; fi
    fi
    echo "   $line"
  done
done
echo "== 2. exact controls on the workstation vs the stage-1 log (whitespace ignored; the log prints about 590 chars)"
for p in 65537 65521; do for k in kill ctl; do
  t=s7_p${p}_K12_xbz_g4_$k
  SW_CORES=$C SW_MEM_GB=1 swarm/sw run M128 -m qslib.msolve run "$W/in/$t.ms" --timeout 200 --mode g2 --linalg 2 \
      --threads 2 --out "$W/ans/$t.answer" > "$W/ans/$t.run.txt" 2>&1
  c=$(grep -A6 "== target ../out/M128/JOBS/in/$t.ms" $L/JOBS_31335058.txt | grep 'head:' \
      | sed 's/^ *head: //; s/ \.\.\.$//' | tr -d ' ')
  l=$(grep -v '^#' "$W/ans/$t.answer" | tr -d '\n ')
  if [ -n "$c" ] && [ "$c" = "${l:0:${#c}}" ]; then eq=yes; else eq=NO; bad=1; fi
  echo "   $t: $(grep -m1 'answer:' "$W/ans/$t.run.txt" | sed 's/^ *//'); cluster head (${#c} chars) equal: $eq"
done; done
echo "== 3. read-out with the rab answers of the stage-2 logs"
for p in 65537 65521; do
  j=$([ $p = 65537 ] && echo 31335059 || echo 31335060)
  body=$(grep -v '^ *$' $L/ans_$j.txt | tail -1)
  echo "   job $j: the driver's last line (answer without # lines): '$body'"
  printf '#Leading ideal data\n#---\n#field characteristic: %s\n#variable order:       X, B, Z, rho, zg0, zt\n#monomial order:       graded reverse lexicographical\n#length of basis:      1 element\n#---\n%s\n' \
      $p "$body" > "$W/ans/s7_p${p}_K12_xbz_g4_rab.answer"
done
SW_CORES=$C SW_MEM_GB=1 swarm/sw run M128 swarm/M128/readout.py "$W/ans" s7_p65537_K12_xbz_g4 s7_p65521_K12_xbz_g4 \
    2>&1 | grep -v '^\[sw\]' | sed "s#$W#WORKDIR#g" | tee "$W/readout.txt"
grep -q 'ALL KILLING at every configuration (2)' "$W/readout.txt" || bad=1
echo "== check_jobS: $([ $bad = 0 ] && echo 'all comparisons hold' || echo 'A COMPARISON FAILED')"
exit $bad
