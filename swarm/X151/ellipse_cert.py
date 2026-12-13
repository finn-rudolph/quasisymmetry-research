"""Exact final check on both ellipses, all real profiles, c03 unrestricted.
Regenerate all ten rows. Compare every decisive resultant with the
Sylvester determinant on a full interpolation grid, then check Bézout.
"""
from ellipse_direct import Family
from sympy import symbols,Poly,QQ,Rational,reduced
from flint import fmpq_mpoly_ctx,fmpq,fmpq_mat,fmpq_poly
from itertools import product
from math import prod

ring=fmpq_mpoly_ctx.get(['R','v','u'])
R,v,u=ring.gens()
def clean(q):
    # Only invertible monomial factors or R-1.
    assert q
    for e in [R,v,u,R-1]:
        while True:
            a,r=divmod(q,e)
            if r:break
            q=a
    return q/q.leading_coefficient()

def transform(f):
    # A,x,r -> R=A^2, u=A I2^2, v=n/(A I2).
    b=f.terms()
    d0=min(a+r-x for (a,x,r),c in b)
    assert all((a+r-x-d0)%2==0 for (a,x,r),c in b)
    raw={((a+r-x-d0)//2,r,x):fmpq(int(c.p),int(c.q)) for (a,x,r),c in b}
    assert len(raw)==len(b)
    return clean(ring.from_dict(raw))

def build(mult):
    a=Family(mult)
    a.build4()
    assert len(a.moves)==15 and len({k for k,n in a.moves})==15
    a.add(5)
    # Verify the substitutions from the original coefficients.
    for key,raw in a.raw.items():
        assert a.replace(raw,a.sub)==a.eqs.get(key,a.Z)
    assert all(k not in a.eqs for k,n in a.moves)
    print('rechecked coefficients',len(a.raw),'family',mult,flush=True)
    assert a.sub['c03']==a.g['c03']
    return a
def full(a):
    g=a.g
    w,A,Ai,I=g['om'],g['A'],g['Ai'],g['I2']
    h=a.coefficient
    z=a.replace(h('Q4',-2),dict(I2=a.Z))
    print('I2=0',z,flush=True)
    assert z==a.red((A-Ai)*w**4+3*w**2/2)
    B=a.red(-Ai*h('C52',0)/4-w*h('C53',1,1)/4+Ai*h('C54',0)/2+h('C54',2))
    raw=[h('Q4',-4),h('C42',0),h('Q5',-4),B]
    A,x,r=symbols("A x r")
    equations=[]
    out={}
    for k,p,(sa,sw,si,d) in zip("FDHK",raw,[(-1,1,2,1),(-1,0,0,1),(-1,1,0,1),(-2,-1,0,0)]):
        assert p and all(y<=0 or t in ('Ai','omi','A','om','I2') for t,y in zip(a.names,p.degrees()))
        q=0
        for m,c in p.to_dict().items():
            i,j,l=m[2]-m[0]-sa,m[3]-m[1]-sw,m[a.idx['I2']]-si
            assert min(i,j,l)>=0 and (j+l)%2==d
            q+=Rational(int(c.p),int(c.q))*A**i*r**j*x**((j+l-d)//2)
        if len(equations)>=2:
            qb,rem=reduced(q,equations,A,x,r,order='grevlex',domain=QQ)
            assert Poly(q-rem-sum(b*c for b,c in zip(equations,qb)),A,x,r,domain=QQ).is_zero
            q=rem
        y=Poly(q,A,x,r,domain=QQ).primitive()[1]
        equations.append(y.as_expr())
        f=transform(y)
        out[k]=f
        print("scaled",k,len(f),f.degrees(),f,flush=True)
    return out
def half(a):
    w=a.g['om']
    h=a.coefficient
    p,q=h('C52',4),h('C53',3,1)
    f=a.red(12*p+18*w*q)
    print('C52[4,0]',p,flush=True)
    print('C53[3,1]',q,flush=True)
    print('half',f,flush=True)
    assert f==8*w**3

def resultant(p,q,i,tag):
    a,b=int(p.degrees()[i]),int(q.degrees()[i])
    assert min(a,b)>0
    y=p.resultant(q,i)
    names=['R','v','u']
    idx=[j for j in range(3) if j!=i]
    bounds=[int(b*p.degrees()[j]+a*q.degrees()[j]) for j in idx]
    assert y and y.degrees()[i]<=0 and all(y.degrees()[j]<=h for j,h in zip(idx,bounds))
    for t in product(*(range(1,h+2) for h in bounds)):
        sub={names[j]:value for j,value in zip(idx,t)}
        def row(z,d):
            f=[0]*(a+b)
            for mon,c in z.subs(sub).to_dict().items():
                assert all(mon[j]==0 for j in idx)
                f[d-mon[i]]=c
            return f
        x0,x1=row(p,a),row(q,b)
        M=fmpq_mat([x[-k:]+x[:-k] for x,s in [(x0,b),(x1,a)] for k in range(s)])
        val=y.subs(sub)
        assert val.is_constant() and ring.constant(M.det())==val
    z=clean(y)
    print('resultant',tag,'matrix',a+b,'grid',bounds,'points',prod(h+1 for h in bounds),
          'degrees',z.degrees(),flush=True)
    return z
def unit(F,D,H,K):
    FH=resultant(F,H,0,'FH')
    FD=resultant(F,D,0,'FD')
    HK=resultant(H,K,0,'HK')
    p=resultant(FH,FD,1,'FH,FD')
    q=resultant(FH,HK,1,'FH,HK')
    def univariate(p):
        c=[0]*(int(p.degrees()[2])+1)
        for (j,k,l),a in p.to_dict().items():
            assert j==k==0
            c[l]=a
        return fmpq_poly(c)
    x,y=univariate(p),univariate(q)
    assert (x.degree(),y.degree())==(72,85)
    d,f,g=x.xgcd(y)
    assert d==1 and x*f+y*g==1
    print('verified Bezout over Q',x.degree(),y.degree(),f.degree(),g.degree(),flush=True)
def main():
    half(build(2))
    unit(**full(build(1)))
    print("BOTH_MOVING_ELLIPSES_EXCLUDED",flush=True)
if __name__=='__main__':main()
