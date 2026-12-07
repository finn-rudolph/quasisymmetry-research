#!/bin/bash
# Run from an isolated copy (outputs stay there).  Setup, from the repository root:
#   R=scratch/M154review/replay; mkdir -p $R/swarm/M154; cp -r swarm/M154/brief swarm/M154/lane $R/swarm/M154/
#   for d in X78 X83 X64 X73 X75 M146 M152 X84; do ln -s $PWD/swarm/$d $R/swarm/$d; done; ln -s $PWD/qslib $R/qslib
#   cp swarm/M154/review/replay_firsttest.sh $R/ && cd $R && ./replay_firsttest.sh   (then cmp each output with the lane file: replay_compare.txt)
# referee replay of the first test and the lane's subwall scripts in an isolated copy (outputs stay in the copy)
PY="taskset -c 0-5 env PYTHONPATH=$PWD MALLOC_ARENA_MAX=2 ../../../.venv/bin/python"
B=swarm/M154/brief; L=swarm/M154/lane; S=swarm/M154/lane/second
ulimit -v 3500000
run() { local out=$1; shift; /usr/bin/time -f "%e s %M kB" -o $out.time $PY "$@" > $out 2>&1; echo "$out: exit $? $(cat $out.time)"; }
run $B/faces_h1.out $B/faces_h.py 1; cmp $B/faces_h1.txt swarm/X83/brief/vwall_faces.txt && echo "h=1 faces identical to X83"
run $B/faces_h0.out $B/faces_h.py 0
run $B/wall_h0.out $B/wall_h0.py
run $B/wall_h0_branches.out $B/wall_h0_branches.py
run $B/wall_h0_const.out $B/wall_h0_const.py
run $B/wall_normal_h0.out $B/wall_normal_h0.py
run $B/wall_normal_h0_uniform.out $B/wall_normal_h0_uniform.py
run $L/supports.out $L/supports.py 6
run $L/supports_h.out $L/supports.py 6 h
run $L/faces_hsym.out $L/faces_hsym.py
run $L/subwall_first.out $L/subwall_first.py
run $L/subwall_first_h.out $L/subwall_first_h.py
run $L/subwall_engine2.out $L/subwall_engine2.py
run $S/subwall_chart.out $S/subwall_chart.py
echo done
