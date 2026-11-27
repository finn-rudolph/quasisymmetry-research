# Last updated 2026-11-26 23:48 by X47
"""At fixed z price certificates after t=s², u=s k3v0, v=s k3v1."""
import sys
from scaled import scale,polynomials
from qslib import singular
from flint import fmpq
p=65521
_,_,ps=polynomials(sys.argv[1])
ctx,qs=scale(ps)
zpoint=int(sys.argv[2])
rows=[f.subs({'z':zpoint}) for f in qs[:-1]]
scr=[singular.ring(p,['t','u','v']),singular.ideal(rows,char=p),'ideal B=std(I);',singular.emit('n','size(B)'),singular.emit('dim','dim(B)'),
     'int k; int orderT=-1; for(k=0;k<=32;k++){if(reduce(t^k,B)==0){orderT=k;break;}}',singular.emit('order','orderT'),
     singular.emit('basis','string(B)')]
ans=singular.run('\n'.join(scr),cores='4-7',timeout=120,max_rss_gb=2.7)
print(ans.summary(),ans.values if ans.ok else ans.reason)
if not ans.ok: raise SystemExit(3)
