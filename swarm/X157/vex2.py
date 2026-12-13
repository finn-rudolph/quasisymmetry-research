from disk import Disk
from vbound import *
def group(a,f,**kw):
    t={}
    w=[kw.get(k,0) for k in a.names]
    for m,z in f.to_dict().items():t.setdefault(sum(int(x)*y for x,y in zip(m,w)),{})[m]=z
    return {k:a.ctx.from_dict(v) for k,v in t.items()}
def wg(p,t,l=None,x=None):
    if l is None:l=p
    if x is None:x=p
    return dict(K=2,r=-2,X=x,**{f'p{i}':p+l*i for i in range(9)},**{f't{i}':t+l*i for i in range(9)})
def denv(*args,**kw):
    e=env(*args,**kw)
    return {n.lower() if n[0] in 'PT' else 'X' if n=='x' else n:v for n,v in e.items()}|{'K':1,'r':1}
def check():
    r=Disk('V',4,'b20 c30 j4',bc=1)
    f=r.run()
    print('lengths',[(k,len(v)) for k,v in f.items()])
    d,j,b,h,o=r.get('d j b20 c30 j4')
    f={k:r.sub(v,H31=0,H40=o+d*d/8,H22=3*h+d*j/4,e=4*b) for k,v in f.items()}
    f={k:r.sub(v,d=0) for k,v in f.items()}
    for c0 in [rat(1),rat(2,3),rat(8,7)]:
        h0,l0=3*c0-4,2-2*c0
        if c0<=1:h0=l0=rat(c0-2,2)
        if c0>1:
            case=denv(Y,Z,l0,l0,c0,2*Z/(Y*h0))
        else:
            case=denv(X+Y,X*(l0*Y-X)/2,l0,l0,c0)
        print('case',c0)
        for k in [(4,3),(4,2),(4,0)]:
            v=f[k]
            if c0<=1:v=r.sub(v,j4=0,H50=0)
            if c0<1:v=r.sub(v,c30=b/3)
            G=group(r,v,**wg(l0,c0,x=h0))
            for w in sorted(G,reverse=True)[:4]:
                z=G[w]
                g=s.factor(coeff(r,z,case))
                print(k,w,len(z),g if len(str(g))<4500 else str(g)[:240],flush=True)
                if g!=0:break
if __name__=='__main__':check()
