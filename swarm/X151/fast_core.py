from fast_series import *
def project(order=3,rows=3,case=0):
    r=Infinity(3,rows)
    g=r.g
    n,ni,A,t,B=[g[j] for j in "nu ni A t b11".split()]
    y=fast(r,1)
    print("first",y["C43"],flush=True)
    assert y["C43"]==-32*g["P"]
    r.replace(dict(P=r.zero))
    y=fast(r,2)
    p=r.pivot(y["Q"],"b02")
    print("solve b02",r.show(p),flush=True)
    y=r.plug(y,dict(b02=p))
    r.replace(dict(b02=p))
    for j,h in y.items():
        if h:print(2,j,len(h),r.show(h),flush=True)
    for k in range(3,order+1):
        y=fast(r,k)
        for j,h in y.items():
            if h:print(k,j,len(h),r.show(h) if len(h)<50 else [(x,int(v)) for x,v in zip(r.names,h.degrees()) if v>0],flush=True)
    return r,y
if __name__=='__main__':
    import sys
    project(*map(int,sys.argv[1:]))
