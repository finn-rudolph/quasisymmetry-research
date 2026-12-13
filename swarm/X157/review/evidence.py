"""Check linked evidence, production files and loaded repository imports."""
from pathlib import Path
from importlib import import_module
from subprocess import check_output
import sys,re

def git(*args):
    return set(check_output(['git',*args],text=True).splitlines())

base='597fd43'
lane=Path('swarm/X157')
tracked=git('ls-files')
snapshot=git('ls-tree','-r','--name-only',base)
paths={p for p in snapshot if p.startswith(str(lane)+'/')}
print(base,'all original lane files',len(paths))
refs=set()
for p in sorted(paths):
    if p.endswith('.md'):
        for link in re.findall(r'\]\(([^)]+)\)',Path(p).read_text()):
            target=link.split('#')[0]
            if target and '://' not in target and '.' in target:
                refs.add(str((Path(p).parent/target).resolve().relative_to(Path.cwd())))
print('Distinct local links',len(refs))
driver=(lane/'check_all.sh').read_text()
jobs=re.search(r'for name in (.*?)\ndo\b',driver,re.S)[1].replace('\\','').split()
assert len(jobs)==18
for job in jobs:
    for ext in ['py','txt']:
        assert str(lane/(job+'.'+ext)) in paths
    import_module(job)
modules=set()
for module in list(sys.modules.values()):
    f=getattr(module,'__file__',None)
    if f and Path(f).resolve().is_relative_to(Path.cwd()):
        path=str(Path(f).resolve().relative_to(Path.cwd()))
        if path.startswith(('swarm/','rounds/','qslib/')) and '/X157/review/' not in path:
            modules.add(path)
print('Repository imports and drivers',len(modules))
paths.update(refs,modules,{'swarm/X151/drop43.txt','swarm/X151/row_lifts.txt',
        'swarm/X153/n_form.txt','swarm/X153/review/fast_check.py',
        'swarm/X160/REVIEW.md','swarm/X152/REVIEW.md','swarm/sw',
        'rounds/R22/aim.md','PROBLEM_STATEMENT.md','OPEN_QUESTIONS.md'})
for k in ['5b666e97','a6ca8763','0b7ac780','c94dfb8a','e8042d77','c2950829',
        '7beb21a4','121e6f10','7e947c5b','379126e2','409e2084','00ab7b15',
        '256043c4','5c4e1065','5120c321','3899a3d5','f362d280','06d4c149']:
    paths.add(f'knowledge/graph/{k}.md')
context={'swarm/X158/result.md':'176cddc','swarm/X159/result.md':'111f857',
         'swarm/X160/REVIEW.md':'cb88b2b','swarm/X161/BRIEF.md':'bb0bddd'}
paths.update(context)
report=lane/'REVIEW.md'
local=set()
for link in re.findall(r'\]\(([^)]+)\)',report.read_text()):
    dest,_,frag=link.partition('#')
    file=(lane/dest).resolve().relative_to(Path.cwd())
    assert file.is_file(),file
    if frag.startswith('L') and frag[1:].isdigit():
        assert int(frag[1:])<=len(file.read_text().splitlines())
    if file.is_relative_to(lane/'review'):
        local.add(str(file))
    else:
        paths.add(str(file))
print('New local referee links',sorted(local))
assert not paths-tracked,paths-tracked
print('Post-snapshot references',sorted(paths-snapshot))
assert not paths-snapshot-context.keys()
assert all(Path(path).is_file() for path in paths)
changed=git('diff','--name-only',base,'--',*sorted(paths))
print('Changes including context',sorted(changed))
assert not changed-context.keys()
for path,commit in context.items():
    assert not git('diff','--name-only',commit,'--',path)
for path in sorted(paths):
    print(path)
print('Verified',len(paths),'files with git ls-files')
