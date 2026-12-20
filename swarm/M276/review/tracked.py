"""Audit original Markdown targets and evidence named in the report."""
from pathlib import Path
import subprocess,re
git=set(subprocess.check_output(['git','ls-files','-z'],text=True).split('\0'))
git.discard('')
lane=Path('swarm/M276')
original={p for p in git if p.startswith(str(lane)+'/') and not p.startswith(str(lane)+'/review/') and not p.endswith('REVIEW.md')}
links=[]
for name in ['BRIEF.md','BRIEF_NOTES.md','result.md','NOTES.md']:
    for path in re.findall(r'\]\(([^)#]+)',(lane/name).read_text()):
        links.append(str((lane/path).resolve().relative_to(Path.cwd())))
print('Original M276 files',len(original),'Markdown links',len(links),'unique targets',len(set(links)))
directories={q for q in links if Path(q).is_dir() and any(p.startswith(q+'/') for p in git)}
print('Directory targets with tracked contents',sorted(directories))
print('Missing links',sorted(set(links)-git-directories))
assert all(str(f) in original for f in lane.iterdir() if f.is_file() and f.name!='REVIEW.md')
paths=(set(links)-directories)|original
paths.update('swarm/X162/'+t for t in ('cartesian.py','terminal.py','level6.py','plateau.txt'))
paths.update('swarm/X312/'+t for t in ('frame.py','conic.py','returnarea.py'))
for entry in ['swarm/X162/criterion.md','swarm/X165/examples.txt','swarm/X165/REVIEW_1.md',
              'swarm/X313/REVIEW.md','swarm/X313/result.md','swarm/X313/statements/DefiniteReduction.md','swarm/X312/returnmode.py',
              'swarm/X312/returnmode.txt','swarm/X162/disk.md','swarm/X165/helix.md',
              'swarm/X164/controls.md','swarm/M275/REVIEW.md','swarm/X312/REVIEW.md',
              'swarm/X312/returnarea.md','swarm/X312/returnexample.md',
              'lean-pressure/statements/PressureRows.md','lean-pressure/statements/DefiniteBoozerDisk.md',
              'lean-pressure/statements/RadialTransport.md','lean-pressure/statements/PressureP6Rigidity.md',
              'lean-pressure/statements/DefiniteCircle.md','rounds/R25/aim.md']:
    paths.add(entry)
for fid in '2d1e44ec bec5ac7b b29712d1 46338eb0 a2d18233 a0ec4287 75fd8d98 cba99382 e775be49 b2332274 b99627ae 9bf982ee fc0f10e6 f7336e11 497c0ed0 dca0c785 809fb40f'.split():
    paths.add('knowledge/graph/'+fid+'.md')
print('Untracked original sources',paths-git)
assert not (paths-git)
print('Verified',len(paths),'files')
report=lane/'REVIEW.md'
if report.exists():
    targets={(lane/p).resolve().relative_to(Path.cwd()) for p in re.findall(r'\]\(([^)#]+)', report.read_text())}
    for t in targets:
        assert t.is_file(),t
        assert str(t) in git or t.parent==lane/'review',t
    print('Review link targets present',len(targets))
