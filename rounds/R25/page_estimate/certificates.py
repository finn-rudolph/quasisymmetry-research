"""Machine checks per statement: data modules, their size, and kernel evaluations.

A module goes to the first statement (paper order) whose proof reaches it."""
import re, sys, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lean_lines as L
from estimate import ROWS
import estimate as E, measure as m
known = {f.stem for f in (m.ROOT / 'lean-pressure/statements').glob('*.md')}
seen = set(); step = collections.defaultdict(lambda: [0] * 5)
fam = collections.defaultdict(collections.Counter)
extra = {'IsodynamicContinuation (_of)': ['IsodynamicContinuation', 'IsodynamicContinuation_of'], 'FiniteOrderFrontier (_of), FiniteOrderCommonLine': ['FiniteOrderFrontier', 'FiniteOrderFrontier_of', 'FiniteOrderCommonLine'], 'Isodynamic joins, zero and nonzero pairing (6 statements)': ['IsodynamicZeroPairingJoin', 'IsodynamicNonzeroPairingJoin', 'IsodynamicJoinTests', 'IsodynamicJoinFixedModes', 'IsodynamicJoinInputs']}
for r in ROWS:
    ns = extra.get(r[3]) or [x for x in re.findall(r'\w+', r[3]) if x in known]
    t = [0] * 5
    for n in ns:
        for x in L.closure('QS.Proofs.' + n, stop=lambda y: y in L.pm):
            if x in seen or (x in L.pm and x != 'QS.Proofs.' + n) or x not in L.info: continue
            seen.add(x); s = L.path(x).read_text()
            k = len(re.findall(r'decide \+kernel|decide\s*\+\s*kernel|:=\s*by\s*kernel_decide', s)); lc = len(re.findall(r'linear_combination|\bring1?\b|ring_nf', s))
            if x.startswith('QS.Data.') and not re.search(r'Example', x):
                t[0] += 1; t[1] += len(s) / 1e6; fam[r[0]][re.match(r'([A-Z][a-z]+(?:[A-Z][a-z]+)?)', x[8:]).group(1)] += 1
            t[2] += k; t[3] += lc; t[4] += 1 if k else 0
    if sum(t[:3]): print('%d %-8s %-50s data files %3d %6.2f MB  kernel evaluations %4d in %3d modules' % (r[0], r[2], r[3][:50], t[0], t[1], t[2], t[4]))
    for q in range(5): step[r[0]][q] += t[q]
for s, t in step.items(): print('STEP', s, 'data files %d, %.0f MB, kernel evaluations %d in %d modules, ring steps %d' % (t[0], t[1], t[2], t[4], t[3])); print('   ', dict(fam[s]))
