PY=/home/d92/Code/mhd/.venv/bin/python
T=swarm/M136/scratch/top/top_p65537_X8_R9.pkl
for J in 2 3 4; do
  $PY -B swarm/M136/lane/stratum.py $T $J swarm/M136/scratch/strat --kinds rab --dumpeqs swarm/M136/scratch/strat/eqs_S$J.pkl > /dev/null
  $PY -B swarm/M136/lane/xcheck_strata.py $T $J swarm/M136/scratch/strat/eqs_S$J.pkl
done
