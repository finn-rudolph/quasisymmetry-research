from elimh import *
from ordinary import Lift
def pull(h,a,v):
    p=h.z
    e=a.idx['n']
    for mm,c in v.to_dict().items():
        assert mm[e]%4==0
        t=h.one*c*h.F**(mm[e]//4)
        for d,k in zip(mm,a.names):
            if not d or k=='n':continue
            assert k in ('E','W','b20','c12'),(k,d)
            t*=dict(E=h.Delta,W=h.g['W'],b20=h.params['b20'],c12=h.params['c12'])[k]**d
        p+=t
    return h.red(p)

def add(h,src):
    a=Lift(1,4,src,True)
    a.replace(b11=a.z)
    a.step(0)
    f1=a.step(1)
    f2=a.step(2)
    v=a.solve(f2['M'],'I4')
    a.replace(I4=v)
    n2=pull(h,a,a.red(a.n**2*a.sub(f2['N'],I4=v)))
    f3=a.step(3)
    # At a linear pole the first cosine vanishes by these two constant pivots.
    a0=a.g['a']
    m=a.red(f1['M']*a.n**2)
    q=a.red(f3['B']*a.n**2)
    assert m==a0*a.diff(m,'a') and q==a0*a.diff(q,'a')
    r=a.red(q*a.diff(a.diff(m,'a'),'c12')-m*a.diff(a.diff(q,'a'),'c12'))
    assert r and a.diff(r,'a').is_constant()
    print('linear order one + three',r)
    f4=a.step(4)
    b4=pull(h,a,a.red(a.n**6*f4['B']))
    fsol=h.solve(n2,"F")
    o2=pull(h,a,a.red(a.n**2*(a.X[2]-a.V[2])/(2*a.y0)))
    return fsol,h.sub(b4,F=fsol),h.sub(o2,F=fsol)


