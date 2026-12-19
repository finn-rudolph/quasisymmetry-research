"""Audit original Markdown links + lane programs and saved outputs against the index."""
from pathlib import Path
import re, subprocess, sys
from urllib.parse import unquote
root=Path.cwd()
base=root/'swarm/X312'
tracked=set(subprocess.check_output(['git','ls-files','-z']).decode().split('\0'))
targets=set()
def add(p):
    p=p.resolve().relative_to(root)
    if (root/p).is_dir():
        assert any(z.startswith(str(p)+'/') for z in tracked)
    else:
        targets.add(str(p))
for f in base.iterdir():
    if f.name=='REVIEW.md' or f.is_dir():continue
    add(f)
    if f.suffix=='.md':
        for s in re.findall(r'\[[^\]]*\]\(([^)]+)\)', f.read_text()):
            if f.name=='onephase.md' and s=='U,V':continue # [Z^it^2](U,V) is a coefficient
            if not s.startswith(('http:','https:')):
                add(f.parent/unquote(s).split('#')[0])
for f in (base/'brief').iterdir():
    if f.is_file():add(f)
for file in (root/'lean-pressure/statements').glob('*.md'):add(file)
for path in ('M185/brief/branches.py','M273/modules.tsv','M273/companions.tsv','X157/disk.py',
             'X157/review/derive.py','X157/lrod.py','X87/boozer.py','X152/meridian.py',
             'X151/principal_rows.txt','X151/speed.py','X151/pole7.py','X151/ellipse_direct.py',
             'X152/angular.py','X152/elimh.py','X152/ftilt.py','X152/logharm.py','X152/lres.py',
             'X152/ordinary.py','X152/pull.py','X153/n_form.txt','X153/hnormal.py','X153/h2odd.py',
             'X153/odd_check.py','X153/verify_lifts.py','X157/vcheck.py','X157/vrows.py',
             'X161/rows.py','X162/cartesian.py','X165/modes.py','X250/section.py'):
    add(root/'swarm'/path)
report=(base/'REVIEW.md').read_text()
for key in set(re.findall(r'\b[0-9a-f]{8}\b',report)):
    if key not in ('14273227','85789024'): # numerical constants in the coefficient tests
        add(root/f'knowledge/graph/{key}.md')
headings=set(re.sub(r'[^a-z0-9 -]', '', s.lower()).replace(' ','-')
             for s in re.findall(r'^#+ (.+)$',report,re.M))
for link in re.findall(r'\[[^\]\n]+\]\(([^)]+)\)',report):
    if link.startswith('#'):
        assert link[1:] in headings, link
    else:
        path=link.split('#')[0]
        assert (base/path).is_file(), link
        if not path.startswith('review/'):add(base/path)
assert all(line.count('$')%2==0 for line in report.splitlines())
assert report.splitlines().count('$$')%2==0
assert report.splitlines().count('~~~')==report.splitlines().count('~~~sh')
print('distinct files',len(targets),'outside git',sorted(targets-tracked))
if targets-tracked:sys.exit(3)
