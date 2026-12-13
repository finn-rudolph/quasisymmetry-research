from infty_series import *
def fast(r,N):
    g=r.g
    data={1:dict(X=g['A'],V=g['P'],U=g['t']),2:dict(V=g['Z']),3:dict(U=g['R']),4:dict(U=g['H'])}
    if N==1:r.norm()
    y=r.step(N,0)
    if N in data:
        sub=data[N]
        for b in [r.X,r.V,r.U]:b[-1]=r.map(b[-1],**sub)
        y=r.plug(y,sub)
    return y
def scan(N=3,rows=3):
    r=Infinity(3,rows)
    for i in range(1,N+1):
        y=fast(r,i)
        print("jets",i,[(len(a[-1]),r.show(a[-1]) if len(a[-1])<12 else "...") for a in [r.X,r.V,r.U]],flush=True)
        for k,j in y.items():
            if j:print("restrictions",i,k,len(j),r.show(j) if len(j)<48 else [(x,int(v)) for x,v in zip(r.names,j.degrees()) if v>0],flush=True)
if __name__=='__main__':
    import sys
    scan(*map(int,sys.argv[1:]))
