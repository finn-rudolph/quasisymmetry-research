"""Check the three explicit equations against X153 H's regular restriction."""
from pathlib import Path
import sys
sys.path.insert(0,"swarm/X153")
from horizon import Horizon
q=Horizon().extend()
text=Path('lean-pressure/QS/Lib/AlgLargeTiltFrame.lean').read_text()
g={**q.g,'w':q.g['K'],'h':q.g['H']}
def form(s):
    f=text.split('def '+s+' (p : Frame A)')[1].split(' :=\n')[1].split('\n\n')[0]
    f=f.replace('p.y','y').replace('^','**')
    lines=f.strip().split('\n  ')
    body=[]
    for l in lines:
        if l.startswith(' ') or l.startswith('+'): body[-1]+=l
        else:body.append(l)
    for l in body:
        if l.startswith('let'):
            var,v=l[4:].split(' := ')
            if not v.startswith('p.'):g[var]=eval(v,{},g)
        else:return eval(l,{},g)
for s,f in [('radial',8*q.field['a']),('spin',32*q.field['s']),('pressure',16*q.R)]:
    z=form(s)
    print(s,len(z),z-f)
    assert z==f
