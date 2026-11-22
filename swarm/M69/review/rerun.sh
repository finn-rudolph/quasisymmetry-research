#!/bin/bash
# Last updated 2026-11-22 15:56 by the batch referee of M68, M69, M73 (Claude Opus 5.5)
# The referee's runs for swarm/M69/REVIEW.md, from a scratch copy of the repository:
#   git archive HEAD swarm/M69 swarm/M68 swarm/M46 swarm/X38 qslib rounds/R8/cluster_out/M43_CORE10 | tar -x -C $SCR
# plus X38's untracked work files linked into $SCR/swarm/X38/work: core11.pkl, l11_best_degasc.st,
# l11_best_degasc_rev.st, l11_third.st, l11_w2,1,3,2,5,1.supp (regenerable by swarm/X38/reproduce.sh).
# Usage: bash swarm/M69/review/rerun.sh SCR   (PY: python of the repository's .venv)
set -eu
SCR=${1:?scratch copy}; PY=${PY:-python}; cd "$SCR"
ulimit -v 3000000; export OMP_NUM_THREADS=1 PYTHONPATH="$SCR"
cp -r "$OLDPWD/swarm/M69/review" review69 2>/dev/null || true
# predictions: X38's sections rebound to a line in the new plane h0 = 7 and to a new line with h, g, s moving (P1)
taskset -c 11 $PY swarm/M69/prior/line_certs.py rebind 2147483647 r7 7,0 3,5 -11,4 4000 work69 > review69/ref_rebind_h7.txt   # 197 s, 1.3 GB
taskset -c 11 $PY swarm/M69/prior/line_certs.py rebind 2147483647 r3d 2,3 -5,7 9,-4 6000 work69 > review69/ref_rebind_3d.txt  # 483 s, 1.3 GB
cp swarm/M69/prior/D_rebind_r7_*.txt swarm/M69/prior/D_rebind_r3d_*.txt review69/
# own gcd reading of M69's stored denominators and of the two new lines
taskset -c 11 $PY review69/ref_gcd.py swarm/M69/prior \
  rebind_ctlh3 2147483647 3,0 -7,2 2,11  rebind_h1 2147483647 1,0 -7,2 2,11  rebind_h5 2147483647 5,0 -7,2 2,11 \
  rebind_l3d 2147483647 3,5 -7,2 2,11  rebind_hline 2147483647 3,1 1234,0 567,0  fresh_fh1 2147483647 1,0 5,3 -4,7 \
  fresh_fh1p2 2147483629 1,0 5,3 -4,7  fresh_f3dp2 2147483629 3,5 -7,2 2,11 > review69/ref_gcd.txt
taskset -c 11 $PY review69/ref_gcd.py review69 rebind_r7 2147483647 7,0 3,5 -11,4 rebind_r3d 2147483647 2,3 -5,7 9,-4 > review69/ref_gcd_newlines.txt
# the syzygy mechanism at new points (on Fq at h0 = 7 and a random h0; on the cubic and a control cone; random)
taskset -c 11 $PY review69/ref_level5.py work69 > review69/ref_level5.txt
# stage-9 fibres on Fq by msolve (M69 used Singular), control on the escape plane 5g0 = 12h0
taskset -c 10 $PY review69/ref_fq_fibres.py w > review69/ref_fq_fibres.txt
