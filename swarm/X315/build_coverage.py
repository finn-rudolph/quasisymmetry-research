"""Recompute the full QS graph and check coverage by both build drivers."""
from pathlib import Path
import contextlib
import graphlib
import io
import re
import sys
with contextlib.redirect_stdout(io.StringIO()):
    import audit
sys.path.insert(0,str(Path(__file__).parent/'cluster'))
from weights import base

g = audit.check.import_graph(audit.root,sorted(audit.files))
assert g == audit.after, sorted(k for k in g if g[k] != audit.after.get(k))
print('Full check.import_graph agrees with the header scan for',len(g),'modules.')
print('Verified project at 8ba1846b9b0d9fc16695928aaf64f0a3793fc61f')
assert not audit.git('diff','--name-only','8ba1846','--','lean-pressure')
for script, prev, count in [('build',audit.base,49),('weights',base,6)]:
    edited = {audit.check.module_of(p.split('/',1)[1])
              for p in audit.git('diff','--name-only',prev,'--','lean-pressure/QS').splitlines()}
    assert len(edited) == count
    affected = set(edited)
    for m in graphlib.TopologicalSorter(g).static_order():
        if g[m] & affected:
            affected.add(m)
    text = (Path(__file__).parent / 'cluster' / (script+'.sh')).read_text().replace('\\\n',' ')
    covered = set()
    print(script,'edits',len(edited),'affected',len(affected))
    for stage, names in re.findall(r'^measure (\w+) lake build (.*)$',text,re.M):
        roots = names.split()
        assert set(roots) <= g.keys()
        s = audit.check.closure(g,roots)
        print(stage,len((s-covered)&affected),'newly covered affected modules',*roots)
        covered |= s
    assert covered >= affected,sorted(affected-covered)
    print('affected tests',*sorted(m for m in affected if m.startswith('QS.Tests.')))
    print('affected outside 44',*sorted(affected-audit.users(g,'PressureRigidity')))
    if script == 'weights':
        print('affected weight modules',*sorted(affected))
        assert not affected & audit.users(g,'ParticularAlgebraicity')
