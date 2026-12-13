"""Highest homogeneous response of Q4 after Q2 reduction."""
from jet import *

def test():
    r,rows=export(free=True,mmax=4)
    g=r.g
    p,x,w,n,k,T,ki,pi=(g[s] for s in "p x w nu k T0 ki pi".split())
    weights=dict(x=1,p=1,pi=-1,w=2,j=3,**{f'p{i}':i+1 for i in range(3,11)})
    F=r.red(g['j']-rows["Q2"]*pi*fmpq(3,8))
    parts=group(r,F,**weights)
    assert max(parts)==3 and 2 not in parts
    r.derivatives["w"]=parts[3]
    W=r.derivatives['x']-x**2
    r.derivatives['x']=x**2
    def d1(f):
        return r.red(f.derivative(r.idx["x"])*W+f.derivative(r.idx["w"])*parts[1])
    f=w
    h=r.zero
    order=["j"]+[f'p{i}' for i in range(3,11)]
    fields=dict(g)
    corr={}
    q=rows['Q4']
    for name in order:
        if q.degrees()[r.idx[name]]<=0:break
        f,h=r.D(f),r.red(r.D(h)+d1(f))
        fields[name]=f
        corr[name]=h
    assert all(s in corr or q.degrees()[r.idx[s]]<=0 for s in order)
    send=[fields[s] for s in r.names]
    def image(poly):
        return r.red(poly.compose(*send))
    parts=group(r,q,**weights)
    print([(key,len(e)) for key,e in parts.items()],flush=True)
    assert max(parts)==12
    for i in (12,11):
        t=image(parts.get(i,r.zero))
        print("weight",i,len(t),flush=True)
        assert not t
    top=image(parts[10])
    for name,val in corr.items():
        top=r.red(top+image(parts[12].derivative(r.idx[name]))*val)
    print("weight 10",len(top),flush=True)
    out=r.red(top.compose(*[r.one if name in ["p","x","w","pi"] else g[name] for name in r.names]))
    print("at (1,1)",out)
    print("normalized",r.red(out*5*n**3/108),flush=True)
    assert r.red(out*5*n**3/108-98*k**2*T+91*k**2*g["I2"]+61*n)==0
if __name__=='__main__':test()
