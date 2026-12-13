"""Read-only evidence check. Run from the repository root with sw run X153."""
import re
from pathlib import Path
from subprocess import check_output
from importlib import import_module
import sys

def git(*args):
    return check_output(['git',*args],text=True).splitlines()

src=Path('swarm/X153')
tracked=set(git('ls-files'))
original=set(git('ls-tree','-r','--name-only','99d9ad4'))
print('X153 files tracked',sum(x.startswith('swarm/X153/') for x in tracked))
paths=set()
for f in src.glob('*.md'):
    if f.name in ('REVIEW.md','INBOX.md'):
        continue
    for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        dest=link.split('#')[0]
        # Exclude [t^i](...) coefficient extractions in displayed math.
        if dest and '://' not in dest and '.' in dest:
            paths.add(str((src/dest).resolve().relative_to(Path.cwd())))
print('distinct local link targets (brief, notes, proofs, result)',len(paths))
assert not paths-tracked,paths-tracked
assert not paths-original,paths-original
assert all(Path(f).is_file() for f in paths)
for script in src.glob('verify_*.py'):
    import_module(script.stem)
imports=set()
for module in list(sys.modules.values()):
    f=getattr(module,'__file__',None)
    if f and Path(f).resolve().is_relative_to(Path.cwd()):
        path=str(Path(f).resolve().relative_to(Path.cwd()))
        if path.startswith(('swarm/','rounds/','qslib/')) and '/X153/review/' not in path:
            imports.add(path)
for path in ['swarm/M23/engine.py','swarm/M23/engine_p.py','swarm/X151/drop43.txt',
             'swarm/X153/Gscaled.txt','swarm/X153/n_form.txt',
             'rounds/R22/strategy/REVIEW.md','swarm/X151/level5.md',
             'swarm/X151/norm_algebraicity.md','swarm/X151/algebraic_rigidity.md']:
    paths.add(path)
for name in ('pressure_fourth_candidate_cert','pressure_frequency_solutions','pressure_frequency_double'):
    paths.add('swarm/X31/runs/'+name+'.json')
print('driver imports',len(imports))
paths.update(imports)
assert not paths-tracked,paths-tracked
assert not paths-original,paths-original
changed=git('diff','--name-only','99d9ad4','--',*sorted(paths))
print('changes since review snapshot, including contextual references',changed)
assert not set(changed)&imports
for path in sorted(paths):
    print(path)
print('source tracking PASS')
