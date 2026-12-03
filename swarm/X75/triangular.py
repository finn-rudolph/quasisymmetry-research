"""Exact linear substitutions with unit pivots, used before the jet-ideal solve."""
def eliminate(e,eq,verbose=True,swaps=None):
    eq=eq.copy()
    names=list(e.vars)
    solved=[]
    # Higher curvature jets and upper profile parameters occur linearly.
    def priority(name):
        if name[0] in 'vz' and name[1:].isdigit():return 40+int(name[1:]) if int(name[1:])>=3 else 10
        if name in ('hFFFF','hFFF','mFFF','mFFG','mFGG','mGGG'):return 29
        if name in ('lFF','lFG','lGG'):return 18
        return 0
    I=e.ring.gens()
    while True:
        best=None
        for k,(row,p) in enumerate(eq):
            if p.is_constant():
                if p: return [(row,p)]
                continue
            for j,d in enumerate(p.degrees()):
                if d!=1:continue
                slope=p.derivative(j)
                if slope.is_constant():
                    key=(priority(names[j]),-len(p),-k,-j)
                    if best is None or key>best[0]:best=(key,k,j,slope.leading_coefficient())
        if best is None:break
        _,k,j,slope=best
        source,p=eq.pop(k)
        expr=I[j]-p/slope
        if verbose:print("pivot",source,names[j],len(expr),"terms",flush=True)
        assert not expr.derivative(j)
        if swaps is not None:swaps.append((j,expr))
        changed=[]
        for row,f in eq:
            if f.degrees()[j]:
                # Horner in just the substituted variable.
                groups={}
                for mon,c in f.terms():
                    ex=list(mon); exponent=ex[j];ex[j]=0
                    groups.setdefault(exponent,{})[tuple(ex)]=c
                val=e.ring.constant(0)
                for i in range(max(groups),-1,-1):
                    val=val*expr
                    if i in groups:val+=e.ring.from_dict(groups[i])
                f=val
            if f:changed.append((row,f))
        eq=changed
        solved.append(names[j])
    print("linear pivots",len(solved),"remaining sizes",[(n,len(p)) for n,p in eq],flush=True)
    return eq
