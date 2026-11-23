# Last updated 2026-11-23 09:14 by M76 (Claude Opus 5.5)
"""Common factors of the chart eliminations (JSON of chart2_elim.py): per target U_m, the irreducible factors in
Q[r, z] (normalised by FLINT, sign fixed) present in the final-row sets of ALL runs; classified as lines r = r0
(z-free), lines z = z0 (r-free) and curves (both variables).  usage: combine2.py file1.json [...]"""
import sys, json
from flint import fmpz_mpoly_ctx, Ordering
R = fmpz_mpoly_ctx.get(['r', 'z'], ordering=Ordering.degrevlex)
sets = {}
for fn in sys.argv[1:]:
    for run in json.load(open(fn))['runs']:
        assert run['last_row_e_u'], (fn, run['seed'], run['target'])
        sets.setdefault(run['target'], []).append(set(run['factors']))
allc = set()
for t, ss in sorted(sets.items()):
    com = set.intersection(*ss); allc |= com
    print('%s: %d runs, %d common factors' % (t, len(ss), len(com)))
for f in sorted(allc, key=lambda s: (len(s), s)):
    p = R.from_str(f) if hasattr(R, 'from_str') else None
    kind = 'r-line' if 'z' not in f else ('z-line' if 'r' not in f else 'curve')
    print('  %-6s %s   (common to targets: %s)' % (kind, f, ','.join(t for t, ss in sorted(sets.items()) if f in set.intersection(*ss))))
