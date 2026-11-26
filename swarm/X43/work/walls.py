# Last updated 2026-11-26 18:39 by X43
"""Parameter face ideals with the slope or surviving parameter kept symbolic."""
import sys
from pathlib import Path
from flint import nmod_poly
from qslib import singular
from inputs import digest,load_rows
from math import comb

def face(row,mode,p):
    val={}
    for ((ih,ig),e),c in row.items():
        choices={'inf':[(-ih-ig,ih,1)],'h':[(ih,ig,1)],'g':[(ig,ih,1)]}
        vals=choices.get(mode)
        if vals is None:
            vals=[(j,ih+ig-j,comb(ig,j)*(-8)**(ig-j)) for j in range(ig+1)]
        for t,u,q in vals:
            key=t,u,e
            val[key]=(val.get(key,0)+int(c)*q)%p
    low=min(t for (t,u,e),c in val.items() if c)
    return {(u,e):c for (t,u,e),c in val.items() if c and t==low}
if __name__=='__main__':
    src=Path(sys.argv[1]); p,rows=load_rows(src); print('SOURCE',digest(src))
    V=['a','b','s','n','m']
    for mode in ('inf','h','g','l'):
        fs=[face(row,mode,p) for row in rows]; pure=nmod_poly([],p)
        for d in fs:
            if all(not any(e) for u,e in d):
                coeff=[d.get((u,(0,)*5),0) for u in range(max(u for u,e in d)+1)]
                pure=pure.gcd(nmod_poly(coeff,p))
        print(mode,'constant-row gcd',pure.factor() if pure else 'none',flush=True)
        gens=['+'.join(str(c)+'*u^'+str(u)+''.join('*%s^%d'%(v,k) for v,k in zip(V,e) if k) for (u,e),c in d.items()) for d in fs]
        code='ring r=(%d,u),(%s),dp; option(redSB); ideal J=%s; ideal G=std(J); print("DIM "+string(dim(G)));print("NGB "+string(size(G))); int i; for(i=1;i<=size(G);i++){print("LM "+string(leadmonom(G[i]))); if(size(G[i])<10){print("GB "+string(G[i]));}}'%(p,','.join(V),','.join(gens))
        r=singular.run(code,timeout=100,max_rss_gb=1)
        print([s[:600] for s in r.output.splitlines() if s.startswith(('DIM','NGB','LM','GB'))],r.ok,r.reason,flush=True)
        if not r.ok: sys.exit(3)
