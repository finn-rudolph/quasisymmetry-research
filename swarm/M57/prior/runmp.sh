#!/bin/bash
# usage: runmp.sh CORE i0 i1
cd /tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M57
ulimit -v 2000000
for i in $(seq $2 $3); do
  timeout 300 taskset -c $1 /home/d92/Code/mhd/.venv/bin/python biv.py gen.degasc.struct.json degasc 172 280 370 mp/D_$i.npz $i > mp/log_$i.txt 2>&1
done
echo finished
