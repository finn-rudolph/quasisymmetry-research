from fast_series import *
def begin(r):
    g=r.g
    A,n=g["A"],g["nu"]
    y=fast(r,1)
    assert y['C43']==-32*g["P"] and all(not z for j,z in y.items() if j!='C43')
    r.replace(dict(P=r.zero))
    y=fast(r,2)
    p=r.pivot(y["Q"],"b02")
    assert p==g['b20']+(2*A**2*g['d']+8*A**2+12*A*g['b11']*n+2*g['d']*n**2-3*n**2)*g['ni']**2/12 or p==r.red(g['b20']+(2*A**2*g['d']+8*A**2+12*A*g['b11']*n+2*g['d']*n**2-3*n**2)*g['ni']**2/12)
    y=r.plug(y,dict(b02=p))
    assert y['C43']==-32*(2*A**2+n**2)/5
    assert all(not z for j,z in y.items() if j!='C43')
    # A=n S, S^2=-1/2. Real profiles force b11=0
    r.rules.insert(0,g["S"]**2+r.one/2)
    r.replace(dict(A=n*g["S"],b11=r.zero,b02=g['b20']+(g["d"]-7)/12))
    assert not any(r.evaluate(2).values())
    return r
def solve(r,y,key,var,label=""):
    value=r.pivot(y[key],var)
    print("solve",label,key,var,len(value),r.show(value) if len(value)<32 else '...',flush=True)
    sub={var:value}
    r.replace(sub)
    return r.plug(y,sub)
def step3(r):
    y=fast(r,3)
    for k,u in y.items():
        if u:print("row3",k,len(u),r.show(u) if len(u)<26 else "...",flush=True)
    y=solve(r,y,"M","c30")
    # Real c30: kill imaginary component
    y=r.plug(y,dict(c03=r.g["c21"]))
    r.replace(dict(c03=r.g["c21"]))
    y=solve(r,y,"C","t")
    y=solve(r,y,"C43","Z")
    return y
def main(N=4):
    r=begin(Infinity(3,3))
    y=step3(r)
    for k,z in y.items():
        if z:print("remain3",k,len(z),r.show(z),flush=True)
    for i in range(4,N+1):
        y=fast(r,i)
        for k,z in y.items():
            if z:print("remain",i,k,len(z),r.show(z) if len(z)<40 else [(t,int(v)) for t,v in zip(r.names,z.degrees()) if v>0],flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
