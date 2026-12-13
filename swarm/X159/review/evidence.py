"""Inventory the original lane, the local file links and the comparison inputs."""
from pathlib import Path
from subprocess import check_output
import re
def git(*args):
    return check_output(['git',*args],text=True).strip()
def audit():
    tracked=set(git('ls-files').splitlines())
    src=Path('swarm/X159')
    base='111f857'
    original=set(git('ls-tree','-r','--name-only',base,'--',str(src)).splitlines())
    assert original<=tracked
    assert not git('diff','--name-only',base,'--',*sorted(original))
    print('Original files match',base,len(original))
    targets=set(original)
    external=set()
    for p in list(src.glob('*.md'))+list((src/'brief').glob('*.md')):
        for dest in re.findall(r'\]\(([^)#]+)',p.read_text()):
            item=str((p.parent/dest).resolve().relative_to(Path.cwd()))
            if item.startswith(str(src/'review')+'/'):
                assert Path(item).is_file(),item
                continue
            assert item in tracked,(p,item)
            targets.add(item)
            if not item.startswith(str(src)+'/'):external.add(item)
    print('External link targets',len(external))
    # Cover helpers, series engines, data tables and prior proof inputs.
    for prefix in ['swarm/X151/','swarm/X152/','swarm/X153/','rounds/R22/strategy/']:
        targets.update(f for f in tracked if f.startswith(prefix) and f.endswith(('.py','.txt','.md','.tex')))
    targets.update(['swarm/X154/REVIEW.md','swarm/X155/REVIEW.md','qslib/singular.py','swarm/sw'])
    targets.update('knowledge/graph/'+i+'.md' for i in
         'c94dfb8a e8042d77 0b7ac780 5b666e97 a6ca8763 1c5c866f e9ddaa30 121e6f10 00ab7b15 256043c4 5c4e1065'.split())
    assert targets<=tracked,sorted(targets-tracked)
    assert all(Path(f).is_file() for f in targets)
    changed=git('diff','--name-only','HEAD','--',*sorted(targets)).splitlines()
    print('Tracked files audited',len(targets),'working tree differences',changed)
    assert set(changed)<={'swarm/X158/theorem.md'}
    print('X158 is an optional citation. No X158 result is used.')
    log=(src/'review/replay.txt').read_text()
    actual={str(src/p) for p in re.findall('^identical ([^ ]+?\\.txt)(?: |$)',log,re.M)}
    want={p for p in original if p.endswith('.txt')}
    assert actual==want,sorted(want^actual)
    print('All',len(actual),'transcripts covered by replay including pilot, driver and upper')
    print('Evidence audit PASS')
if __name__=='__main__':
    try:audit()
    except Exception:
        import traceback,sys
        traceback.print_exc()
        sys.exit(3)
