#!/bin/bash
# Run from an isolated copy (outputs stay there).  Setup, from the repository root:
#   R=scratch/M154review/replay; mkdir -p $R/swarm/M154; cp -r swarm/M154/brief swarm/M154/lane $R/swarm/M154/
#   for d in X78 X83 X64 X73 X75 M146 M152 X84; do ln -s $PWD/swarm/$d $R/swarm/$d; done; ln -s $PWD/qslib $R/qslib
#   cp swarm/M154/review/replay_second.sh $R/ && cd $R && ./replay_second.sh   (then cmp each output with the lane file: replay_compare.txt)
PY="taskset -c 0-5 env PYTHONPATH=$PWD MALLOC_ARENA_MAX=2 ../../../.venv/bin/python"
S=swarm/M154/lane/second
ulimit -v 3500000
run() { local out=$1; shift; /usr/bin/time -f "%e s %M kB" -o $out.time $PY "$@" > $out 2>&1; echo "$out: exit $? $(cat $out.time)"; }
run $S/layers_chart.out $S/layers_chart.py 0
run $S/layers_chart_h1.out $S/layers_chart.py 1
run $S/compare_h0.out $S/compare_h1.py 0
run $S/compare_h1.out $S/compare_h1.py 1
run $S/compare_H.out $S/compare_H.py
run $S/reduce_own.out $S/reduce_own.py
run $S/conclude_own.out $S/conclude_own.py
run $S/controls_own.out $S/controls_own.py
run $S/special_own.out $S/special_own.py
run $S/strata_own.out $S/strata_own.py
run $S/transverse_own.out $S/transverse_own.py
run $S/compare_transverse.out $S/compare_transverse.py
echo done
