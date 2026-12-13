from infty_series import *
def limits(case=0,N=2,maxrows=3):
    r=Infinity(case,maxrows)
    r.norm()
    g=r.g
    y=r.step(1,0)
    print("order 1",[(j,len(z)) for j,z in y.items()])
    for j,z in y.items():
        if z:print(j,r.show(z),flush=True)
    if r.div:
        return r
    z=y["Q4"] if "Q4" in y else next(h for h in y.values() if h)
    if len(z)>1:
        print("Q4 terms",len(z),flush=True)
        return r
    assert r.pivot(z,"b11")==0
    r.replace(dict(b11=r.zero))
    assert not any(r.plug(y,dict(b11=r.zero)).values())
    p=r.pivot(r.U[1]-g["t"],"j2")
    r.replace(dict(j2=p))
    assert r.U[1]==g["t"]
    print("j2",r.show(p),flush=True)
    for j in range(2,N+1):
        y=r.step(j,0)
        print("jets",j,[(len(a[-1]),r.show(a[-1]) if len(a[-1])<18 else "...") for a in [r.X,r.V,r.U]],flush=True)
        if j==2:
            u=r.pivot(y["M"],"I4")
            print("M solves I4",len(u),r.show(u),flush=True)
            r.replace(dict(I4=u))
            y=r.plug(y,dict(I4=u))
        for key,h in y.items():
            if h: print(j,key,len(h),r.show(h) if len(h)<30 else [(nm,int(v)) for nm,v in zip(r.names,h.degrees()) if v>0],flush=True)
    return r
if __name__=='__main__':
    import sys
    limits(*map(int,sys.argv[1:]))
