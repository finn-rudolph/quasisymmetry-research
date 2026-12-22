"""Import closure of QS.Proofs.Rigidity and the direct use of statements.

Prints the statements reached, retired statements not reached, the statement
graph (edges between proofs, through non-statement modules), and sizes.
Reads headers only. Builds nothing."""
import re, sys, pathlib, collections, json
R = pathlib.Path(__file__).resolve().parents[3] / 'lean-pressure'
imp = {}
size = {}
for f in (R/'QS').rglob('*.lean'):
    m = 'QS.' + '.'.join(f.relative_to(R/'QS').with_suffix('').parts)
    s = f.read_text()
    imp[m] = [x for x in re.findall(r'^(?:public )?import (QS\.[\w.]+)', s, re.M)]
    size[m] = len(s.splitlines())
def closure(m, stop=lambda x: False):
    seen = {m}; st = [m]
    while st:
        x = st.pop()
        for y in imp.get(x, []):
            if y not in seen:
                seen.add(y)
                if not stop(y): st.append(y)
    return seen
if __name__ == '__main__':
    top = closure('QS.Proofs.Rigidity')
    print(len(top), 'modules in the closure;', len(imp), 'in all')
    kinds = collections.Counter(m.split('.')[1] for m in top)
    lines = collections.Counter()
    for m in top: lines[m.split('.')[1]] += size.get(m, 0)
    print(kinds, lines)
    st = {m.split('.')[2] for m in imp if m.startswith('QS.Statements.') and not m.endswith('_witness') and '_witness' not in m}
    pr = {s for s in st if 'QS.Proofs.'+s in top}
    print(len(st), 'statements;', len(pr), 'with proof in closure; not reached:', sorted(st-pr))
    pm = {'QS.Proofs.'+s for s in pr}
    for s in sorted(pr):
        c = closure('QS.Proofs.'+s, stop=lambda y: y in pm)
        print(s, '<-', sorted(x.split('.')[-1] for x in c if x in pm and x != 'QS.Proofs.'+s))
