#!/usr/bin/env bash
# M32 gx6: Lang-Weil test of "the generic stage-<st> fibre is empty": for a small prime p and n random second jets
# (P,T,u11,u12,u21) in F_p^5 (type "gen": P, u11, s2, W0 = T+u12 all non-zero; type "inv": P = u11 = 0, s2, W0 non-zero)
# count the F_p-rational points of the fibre (gx5_fp_points.py).  If a component of the stage-<st> solution set dominated
# the space of second jets, the average count per fibre would be about the number of such components (>= 1).
# usage (repository root): gx6_langweil.sh <gen|inv> <stage> <p> <n> <seed>      output appended to runs/gx6.txt
typ=$1; st=$2; p=$3; n=$4; seed=$5
jets=$(python3 - << PY
import random
r = random.Random($seed); p = $p; out = []
while len(out) < $n:
    P, T, a, b, c = [r.randrange(p) for _ in range(5)]
    if "$typ" == "inv":
        P = 0; a = 0
    elif P == 0 or a == 0:
        continue
    if (b + c) % p == 0 or (T + b) % p == 0:
        continue
    out.append("%d,%d,%d,%d,%d" % (P, T, a, b, c))
print(" ".join(out))
PY
)
for jet in $jets; do
  tag=$(echo "$jet" | sed 's/,/_/g; s/-/m/g')
  SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M32 swarm/M32/gx1_export.py "axis:$jet" $p A63 > swarm/M32/runs/gx6_tmp.txt 2>&1
  w0=$(grep "guard W0" swarm/M32/runs/gx6_tmp.txt | head -1)
  SW_MEM_GB=2 swarm/sw run M32 swarm/M32/gx2_reduce.py core_axis_${tag}_p${p}_A63 $st > swarm/M32/runs/gx6_tmp2.txt 2>&1
  red=$(grep "^left" swarm/M32/runs/gx6_tmp2.txt | cut -c1-40)
  f=swarm/M32/runs/core_axis_${tag}_p${p}_A63_red${st}.ms
  if [ ! -s "$f" ]; then echo "$typ p=$p jet ($jet): export/reduce failed" >> swarm/M32/runs/gx6.txt; continue; fi
  vars=$(head -1 $f)
  v1=$(echo $vars | tr ',' '\n' | tail -1); v2=$(echo $vars | tr ',' '\n' | tail -2 | head -1)
  res=$(GX5_TMP=${GX5_TMP:-/tmp} PYTHONDONTWRITEBYTECODE=1 taskset -c 6-9 timeout 1500 .venv/bin/python swarm/M32/gx5_fp_points.py $f $v1 $v2 30 2>&1 | sed 's/.*specialisations, //')
  echo "$typ st=$st p=$p jet ($jet) [$w0] $red: $res" >> swarm/M32/runs/gx6.txt
  rm -f swarm/M32/runs/core_axis_${tag}_p${p}_A63*
done
rm -f swarm/M32/runs/gx6_tmp.txt swarm/M32/runs/gx6_tmp2.txt
