#!/bin/bash
# all 56 coordinate 3-subsets as bases of X9 (projdeg.py), 60 s each, mod 65521
cd "$(git rev-parse --show-toplevel)"
B=$(.venv/bin/python -c "
import itertools
N=['s1v','s2v','nr2','nr3','ni2','h0','g0','s0']
print(' '.join(','.join(c) for c in itertools.combinations(N,3)))")
ulimit -v 2000000
PYTHONPATH=$PWD taskset -c 4-7 .venv/bin/python rounds/R10/panel/work_opus/projdeg.py 65521 1 60 $B
