"""Check local evidence links, imports of prior work and unmodified originals."""
from pathlib import Path
import subprocess,re
def git(*args):
    return subprocess.check_output(['git',*args],text=True).splitlines()
root=Path.cwd()
lane=Path('swarm/X158')
original=set(git('ls-tree','-r','--name-only','6178d50',str(lane)))
files=set(git('ls-files'))
print('X158 original tracked files',len(original))
assert original<=files
assert not git('diff','--name-only','6178d50','--',*sorted(original))
links=set()
for name in original|{str(lane/'REVIEW.md')}:
    path=Path(name)
    if path.suffix!='.md' or not path.exists():continue
    # Remove coefficient extraction [z^i](expression) in the math.
    source=re.sub(r'\[z(?:\^\w+)?\]\(([^()./]+)\)', '',path.read_text())
    for ref in re.findall(r'\]\(([^()]+)\)',source):
        file=ref.split('#')[0]
        if file.startswith(('http:', 'https:')) or not file:continue
        dest=(path.parent/file).resolve().relative_to(root)
        if dest.is_dir():continue
        if dest==lane/'REVIEW.md' or lane/'review' in dest.parents:
            assert dest.exists(),dest
        else:links.add(str(dest))
print('distinct links to evidence or background',len(links))
deps=set('''rounds/R22/strategy/review/rows.py rounds/R22/strategy/REVIEW.md
swarm/X87/boozer.py swarm/X151/ellipse_direct.py swarm/X151/pole7.py
swarm/X151/drop43.txt swarm/X151/drop42.txt swarm/X151/dropQ4.txt
swarm/X160/review/disk.py swarm/X152/review/disk.py qslib/singular.py'''.split())
for id_,modules in [
    (152,'meridian check rates full fpoles transfer ordinary signed'),
    (153,'P_ideal P_degree P_matrix P_reduce unstable end2 verify_unstable verify_P raw_fixed Gscaled hnormal review/sections')]:
    deps.update(f'swarm/X{id_}/{m}.py' for m in modules.split())
print('additional dependency list',len(deps))
for f in sorted((links|deps)-files):print('missing',f)
assert (links|deps)<=files
background={p for p in links if p.startswith('swarm/X161/')}
print('Concurrent reports excluded as premises',sorted(background))
changed=git('diff','--name-only','HEAD','--',*sorted((links|deps)-background))
assert not changed,changed
print('All tracked, X158 originals and dependencies unchanged')
