#!/usr/bin/env bash
# sub-case (ii-b) of (AX) [s(x0) = 0, U(x0) = 0] with symbolic parameters, nominal stage 9: generic part and guard loci
# usage: axb_loci.sh <prime>
cd "$(dirname "$0")/../.."
p=$1; out=swarm/M27/runs/axb_loci.txt
run() {  # label, options, targets
  lab=$1; opts=$2; tag=axbl_$p
  SW_TIMEOUT=3000 swarm/sw run M27 swarm/M27/ax8_lazy.py --L 9 --n2zero 1 --p $p $opts --tag $tag > swarm/M27/runs/${tag}_gen.txt 2>&1
  g=$(grep "GUARDS" swarm/M27/runs/${tag}_gen.txt | cut -c1-200)
  z=$(grep -c "identically 0" swarm/M27/runs/${tag}_gen.txt)
  res=""
  for f in swarm/M27/runs/${tag}_L9_s2v.ms swarm/M27/runs/${tag}_L9_nr3.ms swarm/M27/runs/${tag}_L9_ni3.ms swarm/M27/runs/${tag}_L9_s1v.ms; do
    [ -e "$f" ] || continue
    t=$(basename $f .ms); t=${t##*_}
    res="$res $t: $(swarm/M27/msrun.sh $f 600 2 | sed 's/.*MB: //');"
  done
  echo "p=$p (ii-b) $lab: targets identically zero after elimination: $z;$res $g" >> $out
  rm -f swarm/M27/runs/${tag}_L9_* swarm/M27/runs/${tag}_gen.txt
}
run "generic (h0,g0)" ""
run "locus h0=0" "--h0 0"
run "locus 8h0+g0=0" "--g0 *-8"
run "locus C3=0" "--keep nr3 --on C"
run "locus 16h0+g0=0 (stage 9: expected undecided)" "--g0 *-16"
