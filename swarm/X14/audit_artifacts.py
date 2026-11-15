"""Read-only artifact and certificate audit; no inferred mathematical results."""
import json,re
from pathlib import Path
from decimal import Decimal as D
root=Path('swarm/X14');count=0
for file in root.rglob('*'):
 if not file.is_file():continue
 assert file.stat().st_size<2_000_000,file
 if file.suffix=='.json':json.loads(file.read_text());count+=1
for file in root.glob('runs/certificate_control_N5_K*.json'):
 c=json.loads(file.read_text());assert c['passed']
 assert D(c['contraction_bound'])<1
 assert D(c['selfmap_bound'])<D(c['radius'])
 source=Path(c['source']);s=json.loads(source.read_text())
 assert s['status']=='converged' and s['K']==c['K'] and s['N']==c['N']
 assert len(c['selected_full_columns'])==c['rows']
 assert len(set(c['selected_full_columns']))==c['rows']
print('JSON integrity, file sizes, source links and certificate inequalities PASS',count)
links=0
for file in root.glob('*.md'):
 for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',file.read_text()):
  target=target.strip('<>').split('#',1)[0]
  if not target or '://' in target:continue
  assert (file.parent/target).exists(),(file,target)
  links+=1
print('Markdown local links PASS',links)
