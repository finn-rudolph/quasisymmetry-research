#!/usr/bin/env bash
# M32 gx11: TR test of (AX)(i) on slices.  For each (h,g,s) (rationals "a/b" allowed) and prime p: second jet of symmetric
# type T = -h, u12 = h - g/2, u21 = 2s - h + g/2 (mod p); gx7_export_sym.py (stage 9, (P,u11) symbolic); gx10_lin.py:
# is (invariant stage-9 equations, det of the linearised odd system) the unit ideal?  Output: runs/gx11.txt
# usage (repository root): gx11_tr.sh p "h,g,s" ["h,g,s" ...]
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
  tag=gx11_p${p}_$(echo "$hgs" | sed 's/,/_/g; s/-/m/g; s/\//o/g')
  SW_MEM_GB=2 SW_TIMEOUT=600 swarm/sw run M32 swarm/M32/gx7_export_sym.py --p $p --L 9 --tag $tag -- $T $u12 $u21 > swarm/M32/runs/$tag.log.txt 2>&1
  ok=$(grep -c "True" swarm/M32/runs/$tag.log.txt)
  res=$(SW_MEM_GB=2 SW_TIMEOUT=${TR_TIMEOUT:-300} swarm/sw run M32 swarm/M32/gx10_lin.py $tag 200 2>&1 | grep -E "after constant|maximal minors|Singular" | sed 's/after constant-pivot elimination of //; s/ equations in the odd directions.*/ eqs/; s/maximal minors //; s/Singular, ideal (invariant equations, minors): //' | tr '\n' ';')
  echo "(h,g,s)=($hgs) p=$p [export checks $ok/2]: $res" >> swarm/M32/runs/gx11.txt
  rm -f swarm/M32/runs/$tag.json swarm/M32/runs/$tag.log.txt swarm/M32/runs/${tag}_lin.sing
done
