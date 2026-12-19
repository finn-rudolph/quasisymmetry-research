"""Which companion proofs (and witnesses) import a given module transitively. Usage: users.py <module> ..."""
import json, os, sys, glob
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, '..', '..', '..', 'scratch', 'M273', 'coverage.json')))
deps = d['deps']
LP = os.path.join(here, '..', '..', '..', 'lean-pressure')
names = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(LP, 'QS/Statements/*.lean')))
def closure(r):
    s, st = set(), [r]
    while st:
        x = st.pop()
        if x not in s:
            s.add(x); st.extend(deps[x])
    return s
cl = {n: closure('QS.Proofs.' + n) for n in names}
for m in sys.argv[1:]:
    us = [n for n in names if m in cl[n]]
    mins = [n for n in us if not any(o != n and 'QS.Proofs.' + o in cl[n] for o in us)]
    print(m, '\n  lowest users:', mins, '\n  all users:', len(us))
