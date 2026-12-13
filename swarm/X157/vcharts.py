"""Full compact and horizon comparisons for algebraic.md.
Old side from X153. New side from X157's corrected rows. Only on the
old side apply the deformation. No quotient by chart relations at the
end. The same monomial representatives are used on both sides.
"""
import sys
sys.path.append('swarm/X153')
from vpolar import pull,source
from vcompare import sign
import compact
from horizon import Horizon
from flint import fmpq_mpoly
from pathlib import Path

def deformation(t,f,infty=False,key=None):
    g=t.g
    # I6 is unused and here represents the deformation parameter.
    eta,d,P=g['I6'],g['d'],g['pp']
    for j in ('I6','pp','c21','j4'):
        assert not f.derivative(t.idx[j])
    B=(2-d-eta**4*P)/4
    f=t.map(f,b20=B,b02=t.zero,c03=t.zero,j2=t.zero,
            I4=eta**5*g['I4']-eta*P*(3-2*B)/8)
    wt=dict(c=-1,m=-2,y=0 if infty else 2,n=3,ni=-3,Pi=2,
            b11=2,c12=4,I2=1,I4=0,I6=1,e31=2,e22=4,e13=6)
    active={'x','u','v','a','b','s','z','pp','d','K','c30'}|set(wt)
    assert all(z<=0 or j in active for j,z in zip(t.names,f.degrees()))
    powers={}
    at=[(t.idx[j],v) for j,v in wt.items()]
    for mon,a in f.to_dict().items():
        k=sum(int(mon[j])*v for j,v in at)-wt.get(key,0)
        powers.setdefault(k,{})[mon]=a
    coef={k:t.ctx.from_dict(h).subs({'n':1,'ni':1,'I6':1}) for k,h in powers.items()}
    assert all(not h or k>=0 and k%4==0 for k,h in coef.items()),(key,[(k,str(h)[:200]) for k,h in coef.items() if k<0 or k%4])
    return coef.get(0,t.zero)

def lifted(r,t,f,deg,residual=False,infty=False):
    """Normalize by rho^deg and (G/K)^residual. Use X153 representatives."""
    g=t.g
    x,c,u,v,a,b,s,m,y,z,ww,Pi,d=[g[n] for n in 'x c u v a b s m y z K Pi d'.split()]
    u=t.one if t.tag=='u' else u
    x=t.one if t.tag=='x' else x
    new={**g,'p':u,'T':v,'x':x,'b1':s,'b20':(2-d)/4,'c21':Pi/4+(2-d)*g['b11']/2}
    if infty:
        # Collect Pi before converting the last negative power of ell.
        # In this call f is already a compact polynomial.
        out=t.zero
        for mon,a0 in f.to_dict().items():
            h={n:int(v0) for v0,n in zip(mon,t.names)}
            k=h['m']+h['z']-h['y']
            j=h['m']
            p=h['c']+h['z']
            h['m']=h['z']=h['y']=h['c']=0
            v0=a0*t.one
            while k<0 and p>=2:
                v0*=u*u+v*v
                k+=1
                p-=2
                j+=1
            if k<0:
                assert (k,j,p,h['Pi'])==(-1,1,1,1)
                v0*=ww
                h['Pi']=0
                k=j=p=0
            v0*=m**k*y**j*c**p
            for n,i in h.items():
                if i:v0*=g[n]**i
            out+=v0
        return out
    out=t.zero
    for mon,a0 in f.to_dict().items():
        h={n:int(v0) for v0,n in zip(mon,r.names) if v0}
        k=h.pop('k',0)-h.pop('ki',0)
        assert k%2==0
        k=k//2+int(residual)
        gm=h.pop('gi',0)-h.pop('G',0)+int(residual)
        pc=deg-sum(h.get(n,0) for n in ['p','T','x','a','b'])-2*h.get('b1',0)
        term=a0*t.one
        if gm<0:
            term*=(u*u+v*v)**(-gm)
            pc+=2*gm
        else:term*=m**gm
        if k<0:
            term*=z**(-k)
            pc+=k
        else:term*=y**k
        assert pc>=0
        term*=c**pc
        for n,j in h.items():term*=new[n]**j
        out+=term
    return out

def full(r,P,tag,signed):
    t=Horizon(tag)
    g=t.g
    x,c,u,v,a,b,s,m,y,z,ww,Pi,d=[g[n] for n in 'x c u v a b s m y z K Pi d'.split()]
    u=t.one if tag=='u' else u
    x=t.one if tag=='x' else x
    A=lifted(r,t,P['A'],2)
    B=lifted(r,t,P['B'],3)
    R=lifted(r,t,P['R'],4,True)
    correction=6*g['j4']*y**2*m*c**4
    fields=dict(x=x*x+2*v*z-z*z,u=a*u-b*v,v=a*v+b*u,a=A,b=s,s=B,
                y=2*(u-x)*y,m=-2*a*m,z=2*(x-u)*z,c=t.zero)
    beta=fields.get(tag,t.zero)
    def same(h,f):
        assert h==f,(len(h-f),str(h-f)[:200])
    sigma={k:1 for k in ['x','u','v','a','b','c','z']}|dict(s=2)
    direct={k:f-sigma.get(k,0)*g[k]*beta for k,f in fields.items() if k!=tag}
    for n,f in t.field.items():same(direct[n],deformation(t,f,key=n))
    same(R,deformation(t,t.R)+correction)
    print('Compact',tag or 'absolute','all entries agree. Residual terms',len(R))
    if not tag:return
    # Compare the full horizon polynomial field, including the off-section terms.
    t.extend()
    lift=lambda f:lifted(r,t,f,0,infty=True)
    direct={k:lift(f) for k,f in direct.items() if k not in ['z','m','y']}
    direct.update(y=2*(u-x-a)*y,m=2*(x-u)*m,K=ww*(4*(u-x)-2*a-lift(beta)))
    R0=lift(R)
    corr=6*g['j4']*c**2*y**2*(u**2+v**2)
    same(lift(correction),corr)
    same(R0,deformation(t,t.Q,True)+corr)
    for n,f in t.F.items():same(direct[n],deformation(t,f,True,n))
    same(R0.derivative(t.idx['K']),-3*x**3/4)
    B=(2-d)/4
    chi=13*d*d/16+9*d*B/2-11*d/8+18*B**2-9*B-9*g['c30']+t.one*3/2
    if tag=='u':chi+=17*t.one/8-31*d/16
    same(chi,deformation(t,t.combo,True))
    same(R0.subs(dict(c=0,m=0)),t.map(t.R,H=chi))
    for n,f in t.field.items():same(direct[n].subs(dict(c=0,m=0)),f)
    print('Horizon',tag,'all entries agree. Residual terms',len(R0))
    print('Section check, h =',chi)
    # Restricted charts used in G. On the u chart set v=-J at x=0.
    at=dict(c=t.zero,K=t.zero)
    if tag=='x':at.update(u=t.zero,v=t.zero)
    else:at.update(x=t.zero,v=-g['J'])
    for h,f in [(R0,t.Q)]+[(direct[k],t.F[k]) for k in t.F if k not in ['c','m']]:
        same(t.map(h,**at),t.map(f,**at))
        assert not t.map(h,**at).derivative(t.idx['m'])
    print('Proposition G restrictions checked')
    if tag=='u':
        # W=x^3 w is the coordinate used for Proposition S.
        lam=lift(beta)
        Wdot=ww*(4-x-2*a-4*lam)+3*x*x*Pi*y*(2*v*c*c-c*y*(1+v*v)*m*m)
        atW=direct|dict(K=Wdot)
        norm=c*c-m*y*(1+v*v)
        rel=m*ww-Pi*x**3*c*y
        same(t.D(norm,atW),-2*lam*norm)
        diff=t.D(rel,atW)-(2*(x-1)+4-x-2*a-4*lam)*rel
        assert not divmod(diff,norm)[1]
        # Direct matrix of Delta at F, ell=c^2/(Y(1+v^2)).
        import sympy as sp
        at=dict(x=0,v=0,a=1,b=0,s=0,c=0,y=-4,m=0)
        vs='x v a b s y c'.split()
        for i in vs:
            assert not direct[i].subs(at)
            assert not direct[i].derivative(t.idx['K'])
        mat=sp.Matrix([[-sp.Rational(str(direct[i].derivative(t.idx[j]).subs(at))) for j in vs] for i in vs])
        z0=sp.Symbol('z')
        assert sp.factor(mat.charpoly(z0).as_expr())==(z0-1)**4*(z0-2)*(z0-3)*(z0-4)
        assert (mat-sp.eye(7)).rank()==3
        print('W and fast matrix',mat)
        from n_end import liftN
        t.combo=chi
        t.pdict=dict(b20=B,c21=Pi/4+2*B*g['b11'])
        N0=liftN(t,*signed)
        ref=Path("swarm/X153/n_form.txt").read_text().strip()
        same(N0,fmpq_mpoly(ref,t.ctx))
        print('Full signed section N equals X153, with the p-chart h.')

def run():
    a,Q=source(4)
    ring,_,signed=sign((a,{},dict(N=Q['N'])))
    r,P=pull(a,Q)
    old=compact.derive()
    compact.derive=lambda:old
    for tag in ('','x','u'):
        full(r,P,tag,(ring,signed['N']))
    print('CHARTS_PASS')
if __name__=='__main__':run()
