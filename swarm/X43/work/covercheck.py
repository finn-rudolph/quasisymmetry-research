# Last updated 2026-11-26 18:43 by X43
"""Direct Singular checks of the plane's cover on g=6 for wt-top faces, which scale."""
from pathlib import Path
import sys
from qslib import singular,msolve
from inputs import load_rows,digest
p,rows=load_rows(Path(sys.argv[1])); print('SOURCE', digest(sys.argv[1]),flush=True)
w=(2,4,1,1,2)
def build(p,fix,params):
    V=['a','b','s','n','m','t','z']; ds=[]
    for r in rows:
        high=max(sum(x*y for x,y in zip(e,w)) for h,e in r)
        d={}
        for (hg,e),c in r.items():
            if sum(x*y for x,y in zip(e,w))!=high: continue
            ee=list(e)+[hg[0],0]; val=int(c)*6**hg[1]
            for i,v in enumerate(V):
                if v in fix:
                    val*=fix[v]**ee[i]; ee[i]=0
            ee=tuple(ee)
            d[ee]=d.get(ee,0)+val
        ds.append('+'.join(str(c%p if p else c)+''.join('*%s^%d'%(v,i) for v,i in zip(V,e) if i) for e,c in d.items() if (c%p if p else c)) or '0')
    if params: ds.append('z*t*(8*t+6)-1')
    return ','.join(ds).replace('+-','-')
for tag,fix,vars_,expected in [('a2-only',{'a':1,'b':0,'n':0},'s,m,t,z',None),('slope3',{'t':3},'a,b,s,n,m',3)]:
    code=f'ring r={p},({vars_}),dp; ideal J={build(p,fix,"t" in vars_)}; ideal G=std(J); print("DIM "+string(dim(G)));print("NGB "+string(size(G)));'
    if tag=="a2-only": code+=' print("BASIS "+string(G));'
    r=singular.run(code,timeout=120,max_rss_gb=1.2)
    print(tag,r.ok,r.reason,[l for l in r.output.splitlines() if l.startswith(('DIM','NGB','BASIS'))],flush=True)
    if not r.ok or (expected and 'DIM '+str(expected) not in r.output.splitlines()): sys.exit(3)
