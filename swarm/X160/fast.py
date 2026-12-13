"""Fast pole test on the forced disk even with generic limiting tilt."""
import sys
from faces import raw,reduced,lower,group,weights,Chart

def run():
    r,rr=raw()
    F=reduced(r,rr)
    F['N']=lower(r,F,rr['C43'])
    c=Chart(extra='a0 ab ca db a3 b3 c3 d3 X V1 V2 U1 U2 X1 X2')
    z,e,b=c.get("z b R")    # infinitesimal b, exponent R
    x,v,t,x2,v2,t2=c.get('X1 V1 U1 X2 V2 U2')
    A=c.get('a0 ab ca db')
    env=dict(k=-2*c.J,L=c.J/2,**dict(zip('a b c d'.split(),A)))
    # original p=x+Dlog k and Y. Extract z^(-1-i) jet factors.
    d=dict(Q=4,C=5,N=7)
    originals={}
    for tag,deg in d.items():
        u=F[tag]
        w=group(r,u,weights(1,1,1))
        assert max(w)==deg,(tag,max(w))
        for i in range(3):originals[tag,i]=w[deg-i]
        # At the fast pole X and each stripped torsion jet are small.
        # Through order two only constant oscillator values can enter
        # once fractional powers below order one have been ruled out.
        for i in range(2):
            osc=w[deg-i]-r.sub(w[deg-i],**{k:r.z for k in 'a b c d a3 b3 c3 d3'.split()})
            small=dict(X=1,**{'T'+str(i):1 for i in range(10)})
            assert min(group(r,osc,small),default=2)>=2-i
    def rows(V,T,X,order,ind=False):
        def E(f):return (e*b*c.diff(f,'b') if ind else z*c.diff(f,'z'))
        def mod(f):return c.red(f%((e if ind else z)**(order+1)))
        p,q=V+X,T
        env['X']=X
        for i in range(10):
            env['P'+str(i)],env['T'+str(i)]=p,q
            p=mod(V*((i+1)*p-E(p)))
            q=mod(V*((i+1)*q-E(q)))
        def ev(u):
            return c.red(u.compose(*(env.get(k,c.g.get(k,c.z)) for k in r.names)))
        vs={tag:mod(sum((ev(originals[tag,i])*z**i for i in range(1 if ind else order+1)),c.z)) for tag in d}
        vs['tilt']=mod(V*(X-E(X))-X*X-(0 if ind else c.n**2*z*z))
        return vs
    ff=rows(1+v*e,t*e,x*e,1,True)
    assert all(not c.coeff(u,b=0) for u in ff.values())
    mat=[[c.diff(c.coeff(ff[i],b=1),j) for j in ('X1','V1','U1')] for i in ('tilt','Q','C')]
    (u,_,_),(p,q,h),(a,s,g)=mat
    assert not any(mat[0][1:])
    det=u*(q*g-h*s)
    print('indicial',mat,'det',det.factor())
    assert det==-8*c.one*(b-1)**3*(b-2)*(b-3)*(b-4)/3
    f=rows(1+z*v+z*z*v2,t*z+t2*z*z,x*z+x2*z*z,2)
    one={i:c.coeff(a,z=1) for i,a in f.items()}
    print('one',one)
    assert c.coeff(f['tilt'],z=2)==-x2-x*x-c.n**2
    two={i:c.sub(c.coeff(a,z=2),V1=c.z,X2=-x*x-c.n**2) for i,a in f.items()}
    assert one==dict(tilt=c.z,Q=c.z,C=c.z,N=-32*v)
    assert two["C"]==2*t2
    print("two C =",two["C"])
    rem=c.sub(two["N"],U2=c.z)+32*(2*x*x+c.n**2)/5
    q,r=divmod(rem,two["Q"])
    assert not r
    print("two Q =",two["Q"])
    print("two N at U2=0 is",q,"times two Q - 32(2 X1^2+n^2)/5")
    print('passed')

if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc()
        sys.exit(3)
