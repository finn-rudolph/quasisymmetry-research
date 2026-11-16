#!/usr/bin/env bash
# more generic slices with prescribed parameters (h0,a0,g0,s0), nominal stage 10, p = 65521 (32761 = 1/2 mod p)
cd "$(dirname "$0")/../.." || exit 1
out=swarm/M25/runs/sweep_generic_L10.txt
for pars in "1,1,1,1" "1,-1,2,-1" "-2,3,-1,32761" "32761,2,-3,1" "3,1,-2,-5"; do
  tag=gen2_$$
  M25_CORES=16-19 M25_THREADS=4 SW_TIMEOUT=3000 swarm/sw run M25 swarm/M25/slice.py --L 10 --p 65521 --pars=$pars --msfrom 10 --timeout 1500 --tag $tag > swarm/M25/runs/$tag.txt 2>&1
  par=$(grep '^slice:' swarm/M25/runs/$tag.txt)
  res=$(grep "msolve stage 10" swarm/M25/runs/$tag.txt | sed 's/.*rc \([-0-9]*\) \([0-9.]*\)s -> .*length of basis: *\([0-9]* element[s]*\).*/rc \1, \2 s, basis: \3/')
  unit=$(sed -n '8p' swarm/M25/runs/${tag}_L10.ms.out 2>/dev/null | cut -c1-12)
  echo "$par | $res | first element: $unit" >> $out
  rm -f swarm/M25/runs/${tag}_L10.ms swarm/M25/runs/$tag.txt swarm/M25/runs/${tag}_L10.ms.out
done
