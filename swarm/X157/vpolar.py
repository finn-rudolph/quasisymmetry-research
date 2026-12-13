"""Pull back the three nilpotent rows to the polar flow, verify the deformation."""
from vcompare import image,sub,make,source,group
from vrows import wts
from family import prepared
import polar
from flint import fmpq
def pull(a,U):
    r=polar.polar()
    g=r.g
    gi,k,T,p,x,h=[g[j] for j in ('gi','k','T','p','x','ki')]
    r.derivatives['x']=x*x+2*T*h**2-h**4
    def evaluate(f,top):
        E={'P0':p,'T0':T}
        for n in 'PT':
            for j in range(1,top+1):E[f'{n}{j}']=r.D(E[f'{n}{j-1}'])
        return image(a,f,r,E)
    Q=evaluate(U['Q'],2)
    assert Q.derivative(r.idx['u1'])==8*g['G']/3
    r.last_jets.remove('u1')
    A=r.derivatives['a']=r.red(g['u1']-gi*Q*3/8)
    assert A.degrees()[r.idx['u1']]<=0
    C=evaluate(U['C'],3)
    assert C.derivative(r.idx['b2'])==-g['G']
    B=r.derivatives['b1']=r.red(g['b2']+gi*C)
    assert B.degrees()[r.idx['b2']]<=0
    R=evaluate(U['M'],3)
    assert not evaluate(U['Q'],2) and not evaluate(U['C'],3)
    return r,dict(A=A,B=B,R=R)
def test(base=None):
    if base is None:base=make(3)
    a,Y,F=base
    a,V=source(3,True,base)
    r,Z=pull(a,V)
    t,H=polar.derive()
    assert t.names==r.names
    g=r.g
    wt=wts()|dict(p=1,T=1,a=1,b=1,b1=2,G=2,gi=-2)
    for n,d in zip('ABR',(2,3,4)):
        s=group(r,prepared(r,H[n]),**{z:i for z,i in wt.items() if z in r.g})
        print(n,sorted((i,len(f)) for i,f in s.items()),flush=True)
        assert min(s)==d
        f=Z[n]-s[d].subs(dict(nu=1,ni=1))
        print('difference',len(f),str(f)[:170])
        assert f==(6*r.k**2*g['j4'] if n=='R' else 0)
    w=dict(x=1,a=1,b=2,b1=3)
    z=group(r,Z['R'],**w)
    b,s,X,u,h,T,p,G=[g[j] for j in ('b','b1','x','a','ki','T','p','G')]
    d=2-4*g['b20']
    assert max(z)==6
    assert z[6]==r.red(G*h**2*(4*T*b**3-8*h**2*b**3-7*X**2*b**2-16*X*u*b**2-4*X*b*s+4*s*s)+d*X**2*b*b/2)
    print('Independent tilt leading form matches.')
    print('POLAR_PASS')
if __name__=='__main__':test()
