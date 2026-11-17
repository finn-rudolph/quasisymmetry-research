#!/usr/bin/env bash
# M32 gx12: exact form of the TR test: (invariant stage-9 equations, linearised odd system M w = 0, dP + du11 = 1) unit?
# No determinant is formed, so special slices (h = 0, ...) are covered.  Output: runs/gx12.txt
# usage (repository root): gx12_trker.sh p "h,g,s" ["h,g,s" ...]
p=$1; shift
for hgs in "$@"; do
  read T u12 u21 <<< $(python3 - << PY
from fractions import Fraction as F
p = $p
h, g, s = [F(x) for x in "$hgs".split(",")]
def m(x):
    return x.numerator % p * pow(x.denominator, -1, p) % p
print(m(-h), m(h - g / 2), m(2 * s - h + g / 2))
PY
)
  tag=gx12_p${p}_$(echo "$hgs" | sed 's/,/_/g; s/-/m/g; s/\//o/g')
  SW_MEM_GB=2 SW_TIMEOUT=600 swarm/sw run M32 swarm/M32/gx7_export_sym.py --p $p --L 9 --tag $tag -- $T $u12 $u21 > /dev/null 2>&1
  info=$(SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M32 swarm/M32/gx10_lin.py $tag --ker 2>&1 | grep -E "after constant|KER" | sed 's/after constant-pivot elimination of //; s/ equations in the odd directions.*/ eqs/; s/KER system written: [^ ]* //' | tr '\n' ';')
  res=$(swarm/M32/msrun.sh swarm/M32/runs/${tag}_ker.ms 600 2 | sed 's/.*: rc/rc/')
  echo "(h,g,s)=($hgs) p=$p: $info $res" >> swarm/M32/runs/gx12.txt
  rm -f swarm/M32/runs/$tag.json swarm/M32/runs/${tag}_ker.ms swarm/M32/runs/${tag}_ker.ms.out
done
