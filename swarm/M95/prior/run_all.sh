#!/bin/bash
# Last updated 2026-11-26 08:28 by the prior-art checker of M95 (Claude Opus 5.5)
# Reproduces prior/runs.txt (except the h0 = 0 scan, c0_scan.py, about 20 min; its log is c0_scan_p53.txt).
# From the repository root:  bash swarm/M95/prior/run_all.sh > swarm/M95/prior/runs.txt 2>&1
set -u
R() { echo "== rank_test.py $*"; SW_TIMEOUT=900 swarm/sw run M95 swarm/M95/prior/rank_test.py "$@" 2>&1 | grep -v '^DONE'; }
date '+%Y-%m-%d %H:%M  start'
R 65521 3 5 7 --max 5                 # control: X40's sheet
R 1009 632 45 269 --max 40            # B: M68's non-reduced point mod 1009
R 53 1 12 17 --max 40                 # B: M68 T3's non-reduced point mod 53
R 53 1 3 39 --max 40                  # E_T's point mod 53 (M40, M68 T3)
R 65521 3 5 0 --guard nr2 --max 10    # (ii-a) chart AN, M52's 338
R 65521 5 10 0 --guard nr2 --max 10   # g0 = 2h0: 332
R 65521 12345 6 0 --guard nr2 --max 10
R 65521 0 5 7 --max 5                 # h0 = 0, generic: expected UNIT (the script then stops)
R 65521 0 11 13 --max 5
R 65521 0 1234 4321 --max 5
R 1009 0 5 7 --max 5
R 53 0 46 1 --max 5                   # h0 = 0 on C0 (hits of c0_scan.py)
R 53 0 49 1 --max 5
R 53 0 25 2 --max 5
echo "== s0_excess.py 65521 3 5"
SW_TIMEOUT=900 swarm/sw run M95 swarm/M95/prior/s0_excess.py 65521 3 5 2>&1
echo "== stage-10 free tops at (3, 5, 7) mod 65521 (M25's engine)"
SW_TIMEOUT=600 swarm/sw run M95 -c "
import sys; sys.path.insert(0,'swarm/M25')
from slice import setup, dedupe
E=setup(65521,10,3,0,5,7,verbose=False)
for st in range(5,11):
    E.solve_stage(st); E.solve_core_linear(); E.conditions=dedupe(E.conditions,65521)
    used=sorted({E.names[i] for s2,f in E.conditions for i,d in enumerate(f.degrees()) if d}, key=E.names.index)
    print('stage',st,'core',E.core,'conditions',len(E.conditions),'used',used,'free',[n for n in E.pending if n not in used])
" 2>&1
date '+%Y-%m-%d %H:%M  end'
