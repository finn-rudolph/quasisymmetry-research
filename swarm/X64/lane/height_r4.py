"""Height bound on the fixed-delta variety from the first three prolongations."""
from r4_mod import Model
from flint import nmod_mpoly_ctx,nmod_poly
import random,time


def coefficients(f,j,n,out):
    blocks=[{} for _ in range(n+1)]
    for e,c in f.terms():
        blocks[e[j]][tuple(x for i,x in enumerate(e) if i!=j)]=int(c)
    return [out.from_dict(block) for block in blocks]


def evaluate_line(f,base,direction,p):
    powers={}
    ans=nmod_poly([],p)
    for e,c in f.terms():
        term=nmod_poly([int(c)],p)
        for j,d in enumerate(e):
            if d:
                if (j,d) not in powers:
                    powers[j,d]=nmod_poly([base[j],direction[j]],p)**d
                term*=powers[j,d]
        ans+=term
    return ans


def main():
    m=Model();p=m.p
    ctx=nmod_mpoly_ctx.get(tuple(m.names[:-1]),modulus=p)
    eq=[]
    f,den=m.num0,m.den0
    for k in range(1,4):
        f,den=m.prolong(f,den)
        g=f//f.term_content()
        # Only the inverted variables may have been divided out.
        assert all(e==0 or m.names[i] in ('t','c','d') for i,e in enumerate(f.term_content().degrees()))
        assert g.degrees()[6]==(2,2,3)[k-1]
        eq.append(coefficients(g,6,int(g.degrees()[6]),ctx))
    C,B,A=eq[0];F,E,D=eq[1]
    start=time.monotonic()
    res=(A*F-C*D)**2-(A*E-B*D)*(B*F-C*E)
    unit=res.term_content()
    assert all(e==0 or m.names[i] in ('t','c','d') for i,e in enumerate(unit.degrees()))
    res//=unit
    deg=int(res.total_degree())
    print('R12 unit, degree, length, seconds',unit,deg,len(res),round(time.monotonic()-start,3),flush=True)
    rng=random.Random(977)
    base=[rng.randrange(1,p) for _ in range(6)]
    direction=[rng.randrange(1,p) for _ in range(6)]
    uni=nmod_mpoly_ctx.get(('s','j'),modulus=p)
    pol=[]
    for cs in eq:
        terms={}
        for i,cf in enumerate(cs):
            for j,v in enumerate(evaluate_line(cf,base,direction,p)):
                if v: terms[j,i]=int(v)
        pol.append(uni.from_dict(terms))
    assert [f.degrees()[1] for f in pol]==[2,2,3]
    vals=[]
    for i,j in ((0,1),(0,2),(1,2)):
        rr=pol[i].resultant(pol[j],1)
        vec=[0]*(rr.degrees()[0]+1)
        for e,c in rr.terms():vec[e[0]]=int(c)
        vals.append(nmod_poly(vec,p))
    units=nmod_poly([1],p)
    for w,e in enumerate(unit.degrees()):
        units*=nmod_poly([base[w],direction[w]],p)**e
    q,r=divmod(vals[0],units)
    assert not r and q.degree()==deg
    print('base',base,'direction',direction,'R12 primitive restricted degree',q.degree(),flush=True)
    gh=q.gcd(vals[1]).gcd(vals[2])
    print('common gcd on line',gh,flush=True)
    assert gh.is_one()
    # An infinite j-fibre requires A=0, the leading j^3 coefficient T of the
    # third equation to vanish, and D=0. A is linear and primitive in u.
    uidx=4
    u=ctx.gen(uidx)
    au=A.derivative(uidx)
    a0=A-au*u
    assert not a0.derivative(uidx) and len(au)==1
    assert all(not v or m.names[k] in ('t','c','d') for k,v in enumerate(au.degrees()))
    T=eq[2][3]
    assert all(T.degrees()[k]==0 for k in (1,4,5)) and T
    du=D.degrees()[uidx]
    coeffs=[{} for _ in range(du+1)]
    for e,co in D.terms():
        ex=list(e); power=ex[uidx];ex[uidx]=0
        coeffs[power][tuple(ex)]=int(co)
    restr=sum((ctx.from_dict(cf)*(-a0)**k*au**(du-k) for k,cf in enumerate(coeffs)),ctx.constant(0))
    groups={}
    for e,co in restr.terms():
        ex=list(e);key=(ex[1],ex[5]);ex[1]=ex[5]=0
        groups.setdefault(key,{})[tuple(ex)]=int(co)
    gcd=T
    for cf in groups.values():
        gcd=gcd.gcd(ctx.from_dict(cf))
    gcd//=gcd.term_content()
    print('infinite-fibre check: u coefficient',au,'T terms',len(T),'gcd after torus units',gcd)
    assert gcd.is_constant()
    return eq


if __name__=='__main__':
    main()
