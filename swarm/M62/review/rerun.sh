#!/bin/bash
# Referee of M62: rerun of Part A and Part B from a git-archive copy of the repository (cores 4-7, < 3 GB).
# usage: rerun.sh <repo copy> <scratch dir>     (the repo copy: git archive HEAD swarm/M31 swarm/M50 swarm/M62 swarm/M43
#   swarm/M54/runs/iib_A_L10.json rounds/R8/cluster_out/M43_CORE10 qslib | tar -x -C <repo copy>; plus
#   swarm/M31/runs/iia_L10.json, which git does not hold: sha256 589e1d85..., = the fresh qexp dump of Part B)
R=$1; W=$2; PY=${PY:-$R/../.venv/bin/python}   # set PY to the repository's .venv/bin/python
export PYTHONPATH=$R/swarm/M62:$R MALLOC_ARENA_MAX=2
ulimit -v $((3*1024*1024)); mkdir -p $W/w_a1 $W/w_a2 $W/rf $W/B; cd $R
t() { local s=$(date +%s.%N); echo "### $*"; taskset -c 4-7 "$@"; echo "### exit $? $(echo "$(date +%s.%N) - $s" | bc) s"; }
t $PY swarm/M62/prior/harm_sym.py --dump $W/harm_sym.sing | tail -3                      # 66 s
t $PY swarm/M50/elim_line.py $W/harm_sym.sing $W/harm_elim.out sym | grep -v "^CORE" | tail -3   # 38 s
t $PY swarm/M62/qexp_dump.py 10 sym sym sym 0 $W/qexp_sym_L10.json                      # 18 s
sha256sum $W/harm_sym.sing $W/harm_elim.out.core $W/qexp_sym_L10.json
t $PY swarm/M62/chk_flint.py a1 $W/harm_sym.sing $W/qexp_sym_L10.json
t $PY swarm/M62/chk_sing.py a1 $W/harm_sym.sing $W/qexp_sym_L10.json $W/w_a1
C10=rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz
t $PY swarm/M62/chk_flint.py a2 $W/harm_elim.out.core $W/harm_elim.out.core.log $C10
t $PY swarm/M62/chk_sing.py a2 $W/harm_elim.out.core $W/harm_elim.out.core.log $C10 $W/w_a2
t $PY swarm/M62/diff_copies.py > $W/diff_copies.txt
t $PY swarm/M62/prior/harm_sym.py --own --dump $W/own_sym.sing | tail -2                 # 66 s
t $PY swarm/M50/elim_line.py $W/own_sym.sing $W/own_elim.out sym | grep -v "^CORE" | tail -2    # 48 s
sha256sum $W/own_elim.out.core                       # M50's elim_sym.core.out: 415b9ca9...
t $PY swarm/M62/review/own_d030.py $W/own_sym.sing $W/own
t $PY swarm/M62/review/pass9_only.py $W/own_sym.sing $W/own_p9      # 1 min
t $PY swarm/M62/review/pass9_only.py $W/harm_sym.sing $W/harm_p9
t $PY swarm/M62/struct_rows.py $W $W/qexp_sym_L10.json swarm/M31/runs/iia_L10.json swarm/M31/runs/iib_L9.json
t $PY swarm/M62/review/referee_faults.py $W $W/rf $C10
for f in r1_syntax r2_inideal r3_nonunit r4_unit r5_dup; do mkdir -p $W/rf/w_$f
  t $PY swarm/M62/chk_flint.py a1 $W/rf/$f.sing $W/qexp_sym_L10.json; t $PY swarm/M62/chk_sing.py a1 $W/rf/$f.sing $W/qexp_sym_L10.json $W/rf/w_$f; done
for f in r6_core10 r7_core10; do mkdir -p $W/rf/w_$f
  t $PY swarm/M62/chk_flint.py a2 $W/harm_elim.out.core $W/harm_elim.out.core.log $W/rf/$f.json.gz
  t $PY swarm/M62/chk_sing.py a2 $W/harm_elim.out.core $W/harm_elim.out.core.log $W/rf/$f.json.gz $W/rf/w_$f; done
t $PY swarm/M62/run_partB.py $W/B                                                         # 122 s
mkdir -p $W/B/partB/w_h0 $W/B/partB/w_g6
t $PY swarm/M62/harm_gen.py 10 0 sym 0 0 $W/B/partB/b5_h0.sing --pivcall sym sym 0 | tail -1   # 31 s
t $PY swarm/M62/chk_flint.py a1 $W/B/partB/b5_h0.sing swarm/M31/runs/iia_L10.json h0=0
t $PY swarm/M62/chk_sing.py a1 $W/B/partB/b5_h0.sing swarm/M31/runs/iia_L10.json $W/B/partB/w_h0 h0=0
t $PY swarm/M62/harm_gen.py 10 sym 6 0 0 $W/B/partB/b5_g6.sing --pivcall sym sym 0 | tail -1   # 40 s
t $PY swarm/M62/chk_flint.py a1 $W/B/partB/b5_g6.sing swarm/M31/runs/iia_L10.json g0=6
t $PY swarm/M62/chk_sing.py a1 $W/B/partB/b5_g6.sing swarm/M31/runs/iia_L10.json $W/B/partB/w_g6 g0=6
echo ALLDONE
