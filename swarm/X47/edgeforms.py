# Last updated 2026-11-26 23:51 by X47
"""Find exact lowest-order constraints and common factors on each parameter wall."""
import pickle,sys
from functools import reduce
from flint import fmpq_mpoly_ctx,fmpq
from qslib import singular
def build(path):
    data=pickle.load(open(path,'rb'))
    names=['x','z','w','h','s','g']
    ctx=fmpq_mpoly_ctx.get(tuple(names),ordering='degrevlex')
    return names,ctx,[ctx.from_dict({tuple(map(int,m)):fmpq(*v) for m,v in row.items()}) for row in data['polys']]
if __name__=='__main__':
    ns,ctx,rows=build(sys.argv[1])
    for edge in ('h','s','g'):
        R=[f.subs({edge:0}) for f in rows]
        best=min(filter(bool,R),key=len)
        print(edge,'shortest',best.factor(),'common',str(reduce(lambda a,b:a.gcd(b),R))[:650],flush=True)
        if edge in ('h','g'):
            vs=['x','z','w']
            par=[n for n in ('h','s','g') if n!=edge]
            sc=[singular.ring(0,vs,params=par),'option(redSB);',singular.ideal(R),'ideal B=std(I);',
                singular.emit('G','string(B)')]
            ans=singular.run('\n'.join(sc),cores='4-7',timeout=40,max_rss_gb=2.5)
            print('face',edge,ans.summary(),ans.values['G'][:2300] if ans.ok else ans.reason,flush=True)
            if not ans.ok: raise SystemExit(3)
