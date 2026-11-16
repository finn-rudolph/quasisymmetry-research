"""Small exact reducers with replayable polynomial elimination traces."""
def eliminate(eqs,ctx,protected=(0,1)):
    eqs=[f for f in eqs if f];X=list(ctx.gens());trace=[]
    while True:
        best=None
        for ei,e in enumerate(eqs):
            dd=e.to_dict(); candidates={};bad=set()
            for mon,c in dd.items():
                support=[j for j,v in enumerate(mon) if v]
                if len(support)==1 and mon[support[0]]==1:candidates[support[0]]=c
                else:bad.update(support)
            for j,c in candidates.items():
                if j in bad or j in protected:continue
                key=(len(dd),-j)
                if best is None or key<best[0]:best=(key,ei,j,c)
        if best is None:break
        _,ei,j,c=best;e=eqs.pop(ei);rhs=-(e-c*ctx.gen(j))/c
        trace.append(dict(variable=j,pivot=str(e),coefficient=str(c),rhs=str(rhs)))
        subst=list(ctx.gens());subst[j]=rhs
        eqs=[f.compose(*subst) if f.degrees()[j]>0 else f for f in eqs]
        X=[f.compose(*subst) if f.degrees()[j]>0 else f for f in X]
        eqs=[f for f in eqs if f]
    return eqs,X,trace
