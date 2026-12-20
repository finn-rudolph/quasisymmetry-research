"""M296: X157's reduced V rows Q,C,M,N (vrows.source) -> strings; sizes and top jets."""
import sys, pickle, time
from pathlib import Path
sys.path.insert(0,str(Path('swarm/X157').resolve()))
import vrows
r,F=vrows.source()
names=list(r.g.keys())
out={}
for name,f in F.items():
    deg=f.degrees()
    idx={n:i for i,n in enumerate(names)}
    used=[n for n in names if deg[idx[n]]>0]
    print(name,len(f),'terms; vars',used)
    out[name]=str(f)
pickle.dump(dict(rows=out,names=names),open('scratch/M296_review/vred.pkl','wb'))
for n in 'QCM':
    print(n,'=',out[n])
print('derivative rules',{k:str(v) for k,v in r.derivatives.items() if k in ('k','ki','x','P0','T0')})
