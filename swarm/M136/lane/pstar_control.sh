PY=/home/d92/Code/mhd/.venv/bin/python
# M136 positive control: P*'s constants mod 65537 (the brief's build_l5_pstar), strata 1, 2 at rung 0: level 4 only (N_2..N_12, no E, D; exact -l 2) and level 5 (all). Needs the dump of: build_l5.py --top --p 65537 --nmax 9 --Kxi 12 --dump swarm/M136/scratch/top/top_p65537_X12_R9.pkl
T=swarm/M136/scratch/top/top_p65537_X12_R9.pkl
F=hF=37649,hFF=36211,omF=27251,lFF=6766,lGG=51908
for J in 1 2; do
  D=$(seq -s, $((J+1)) 9 | sed 's/\([0-9]\+\)/D\1/g')
  E=$(seq -s, 1 $((J-1)) | sed 's/\([0-9]\+\)/E\1/g')
  $PY -B swarm/M136/lane/stratum.py $T $J swarm/M136/scratch/strat --Kxi 12 --nmax 9 --fix $F --drop $D,$E --tag _pstar_l4 --kinds rab --run 300 --linalg 2 | grep -E "RUN"
  $PY -B swarm/M136/lane/stratum.py $T $J swarm/M136/scratch/strat --Kxi 12 --nmax 9 --fix $F --tag _pstar_l5 --kinds rab --run 300 --linalg 44 | grep -E "RUN"
done
