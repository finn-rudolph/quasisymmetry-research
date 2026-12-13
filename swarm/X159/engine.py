"""Cross-check the two disk engines and both versions of the large-tilt chart."""
from gq import generic,setup
from hfront import Nlift
from pole7 import build as particular
from polar import derive
import sys
sys.path.insert(0,'swarm/X152')
from transfer import raw,reduced,lower,delta,group

def two_engines():
    r,rows=raw()
    F=reduced(r,rows)
    F['N']=lower(r,F,rows['C43'])
    q,B=particular()
    change={'x':'X','nu':'n','ni':'h','ki':'L'}
    M={k:r.g.get(change.get(k,k),r.z) for k in q.names}
    for key in ('j2','j4','c03'):M[key]=r.z
    for k,v in M.items():
        if k not in ('j2','j4','c03') and not v:
            assert not any(B[j].degrees()[q.idx[k]]>0 for j in F),k
    for j,bound in zip('QCMN',(2,3,4,5)):
        a=B[j].compose(*(M[k] for k in q.names))
        b=F[j]-delta(r,F[j])
        assert not r.red(a-b),(j,len(a),len(b))
        # Top degree and profile decomposition used in the moment lemma
        g=dict(X=1)
        g.update({k+str(i):i for k in 'PT' for i in range(10)})
        parts=group(r,b,g)
        assert max(parts)==bound
        top=parts[bound]
        assert r.diff(top,'b20')==4*r.diff(top,'pp')
        assert r.diff(top,'b02')==-2*r.diff(top,'pp')
        print('engines agree',j,len(b),'terms, leading',len(top))
    def direct(h):return delta(r,r.sub(h,a=r.z,b=r.z))
    x,p,n,h,c,d=r.get('X P0 n h c d')
    assert not direct(rows['Q2'])
    assert direct(rows['C32'])==-d/2
    assert direct(rows['Q3'])==2*c*p+3*d*n
    assert direct(rows['H'])==r.red(2*c*(p-x)+d*(3*n+2*h*x*p))
    assert delta(r,direct(F['N']),'a3 b3 c3 d3')==(3*r.g['c3']-r.g['a3'])/5
    # The particular polar row H has slope in D^2 beta which must also be included.
    p0,t=derive()
    gg=p0.g
    G,T,beta,nu,ki,I=[gg[k] for k in 'G T b nu ki I2'.split()]
    assert t['C'].derivative(p0.idx['b2'])==-G
    assert t['H'].derivative(p0.idx['b2'])==G*(16*T*ki**2-14*ki**4*nu+4*ki**2*(beta+I)+2*nu)
    print('forced changes to the original polar field and quartic checked')
    return r,r.sub(direct(F['N']),a3=r.z,b3=r.z,c3=r.z,d3=r.z)

def direct_lift(q,r,f):
    g=q.g
    u,v,a,b,z,X,j,m,c,n,ni=[g[k] for k in 'u v a b z x J m c n ni'.split()]
    values=dict(P0=u,T0=v,P1=a*u-b*v,T1=a*v+b*u,X=q.one,
                c=j*n*X,d=n*z,k=q.one,L=q.one,h=ni,n=n,I2=g['I2'],b02=g['b02'],pp=q.pdict['pp'])
    wt=dict(X=1,P0=1,T0=1,P1=2,T1=2,c=2,d=2)
    out=q.zero
    for mon,cf in f.to_dict().items():
        tab={v:int(i) for v,i in zip(r.names,mon) if i}
        assert tab.get('c',0)+tab.get('d',0)==1 and set(tab)<=set(values)
        E=5-sum(i*wt.get(k,0) for k,i in tab.items())
        p=tab.get('k',0)-tab.get('L',0)
        assert p%2==0 and E>=0 and 2-p>=0
        t=c**E*m**(1-p//2)*cf
        for k,b0 in tab.items():t*=values[k]**b0
        out+=t
    return q.red(out)

def reciprocal(q):
    g=q.g
    u,v,a,b,z,X,j,m,c,n,ni,K=[g[k] for k in 'u v a b z x J m c n ni K'.split()]
    # I=j; both conjugate identities follow. No constraint on the later H2 sign here.
    D=generic(setup(withN=False),20)
    f=n*c*m*z
    C=j*n*c
    p1=a*u-b*v
    # K denotes w in q.r and is absent in q.h. Remove the independent T5 source.
    r0=D.map(D.r,z=f)
    h0=D.map(D.h,z=f,H=D.zero)
    assert not q.red(q.map(q.R0,x=z)-r0-2*(1+C)*z*(u-C))
    assert not q.red(q.map(q.N0,x=z)-h0-4*(1+C)*z*(p1-(2*u-C)*(u-C))/15)
    assert not q.red(q.map(q.D(f,q.FF),x=z)-D.map(D.ff['z'],z=f))
    print('reciprocal decomposition at the growing sign checked')
def main():
    r,t=two_engines()
    q=setup()
    h=direct_lift(q,r,t)
    assert h==q.red(q.N0-Nlift(q,False))
    print('direct N lift checked',len(h))
    reciprocal(q)
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

