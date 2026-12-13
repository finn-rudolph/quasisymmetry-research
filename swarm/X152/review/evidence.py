from pathlib import Path
from subprocess import check_output
import re
def git(*cmd):
    return check_output(['git',*cmd],text=True).strip()
tracked=set(git('ls-files').splitlines())
lane=Path('swarm/X152')
seen={s for s in tracked if s.startswith(str(lane)+'/') and not s.startswith(str(lane)+'/review/')}
print('X152 last change',git('log','-1','--format=%h','--',str(lane)))
print('tracked lane files',len(seen))
print('tracked files changed since cd5ab96',git('diff','--name-only','cd5ab96','--',str(lane)))
for p in lane.glob('*.md'):
    if p.name=='REVIEW.md':continue
    for target in re.findall(r'\]\(([^)#]+)',p.read_text()):
        q=(lane/target).resolve().relative_to(Path.cwd())
        if str(q) not in tracked:print('check',p,target,q)
        else:seen.add(str(q))
for s in ['swarm/X151/drop43.txt','swarm/X151/drop42.txt','swarm/X151/dropQ4.txt','swarm/X153/review/sections.py','rounds/R22/strategy/review/rows.py','swarm/X31/result.md','swarm/M23/theorem.md']:
    if s not in tracked:print('check',s)
    else:seen.add(s)
for script in 'Gscaled P_ideal P_matrix P_reduce end2 fast_space hnormal verify_P verify_unstable'.split():
    found=set(tracked).intersection({'swarm/'+c+'/'+script+'.py' for c in ('X151','X153')})
    assert found,script
    seen.update(found)
for p in ['swarm/X153/review/fast_check.py','swarm/X31/closure_proof.md','swarm/X31/runs/closure_arb.txt']:
    assert p in tracked
    seen.add(p)
for target in re.findall(r'\]\(([^)#]+)',(lane/'REVIEW.md').read_text()):
    q=(lane/target).resolve().relative_to(Path.cwd())
    if str(q).startswith(str(lane)+'/review/'):
        assert q.is_file(),q
    else:
        assert str(q) in tracked,q
        seen.add(str(q))
print('tracked lane plus resolved evidence files',len(seen))
print('absent from disk',[p for p in seen if not Path(p).is_file()])
print('compared to tracked sources',git('diff','--name-only','HEAD','--',*seen))
replay=(lane/'review/replay.txt').read_text()
runs=re.findall(r'^([a-zA-Z/]+) ([\d.]+) s (\d+) kB$',replay,re.M)
print('runs',len(runs),'seconds',round(sum(float(s) for _,s,_ in runs),2),'peak kB',max(int(k) for _,_,k in runs))
print('unreplayed',sorted(p for p in tracked if p.startswith(str(lane)+'/') and not p.startswith(str(lane)+'/review/') and p.endswith('.txt') and p not in [str(lane/(j+'.txt')) for j,s,k in runs]))
for line in replay.splitlines():
    if line.startswith(('+','-')) and not line.startswith(('+++','---')) and not re.match(r'^[+-][.\d]+ ',line):
        print('check diff',line[:200])
assert not 'FAILED' in replay
for group in replay.split('--- swarm/X152/')[1:]:
    minus,plus=([re.sub(r'^[.\d]+ ','',line[1:]) for line in group.splitlines()
                 if line.startswith(sign) and not line.startswith(sign*3)] for sign in '-+')
    assert minus==plus,group[:30]
    print(group.split('.txt')[0],len(plus),'lines equal after stripping elapsed time')
