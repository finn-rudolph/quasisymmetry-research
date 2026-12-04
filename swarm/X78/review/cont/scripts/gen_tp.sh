#!/bin/bash
W=${W:?set W to a git-archive copy of HEAD (swarm/X78 X75 X73 X64 M126, qslib) with swarm/X78/scratch/res_L6.json}
cd "${REPO:?set REPO to the repository root}"
for p in 65521 65537; do
  /usr/bin/time -v env PYTHONPATH=$W SW_MEM_GB=4 SW_TIMEOUT=2400 swarm/sw run X78 $W/swarm/X78/torus_level6.py $p full --guard --balanced-guard --seconds 0 > $W/gen_tp_$p.out 2> $W/gen_tp_$p.err
  echo "rc $? $p" >> $W/gen_tp.done
done
