"""Check the lane's local citations and the copy used in the referee replay."""
import subprocess,re
from pathlib import Path
here=Path(__file__).resolve().parents[1]
root=here.parents[1]
base='ad55504f54452810d9d32fa54d86683dcdcb3023'
def git(*cmd):
    return subprocess.check_output(['git',*cmd],cwd=root).decode()
tracked=set(git('ls-files').splitlines())
lane={p for p in tracked if p.startswith('swarm/X151/')}
print('X151 git ls-files',len(lane))
assert not git('diff','--name-only',base,'--','swarm/X151',':(exclude)swarm/X151/REVIEW.md',':(exclude)swarm/X151/review')
evidence=set()
missing=[]
for path in sorted(here.glob('*.md')):
    for link in re.findall(r'\]\(([^)\s]+)\)',path.read_text()):
        dest=link.split('#',1)[0]
        if not dest:continue
        f=(here/dest).resolve().relative_to(root).as_posix()
        if f not in tracked:
            if f.startswith('swarm/X151/review/'):continue
            missing.append((path.name,link))
        else:evidence.add(f)
extra='''swarm/X154/REVIEW.md swarm/X153/REVIEW.md swarm/X155/result.md swarm/M141/BRIEF.md
swarm/X31/runs/pressure_frequency_solutions.json swarm/X31/runs/pressure_double_reduced.json swarm/ORCH/referee_round3.md swarm/X87/REVIEW_1.md
swarm/X85/REVIEW.md swarm/X28/higher_order_reduction.md rounds/R22/strategy/REVIEW.md'''.split()
for f in extra:assert f in tracked,f
assert not missing,missing
print('local linked files',len(evidence),'plus direct checks',len(extra))
print('external to lane',*sorted(set(extra)|{p for p in evidence if p not in lane}),sep='\n')
for p in (here/'review').glob('*'):
    if p.is_file():assert p.stat().st_size < 2000000
