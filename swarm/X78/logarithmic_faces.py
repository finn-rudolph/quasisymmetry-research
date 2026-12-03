"""Intrinsic Laurent rows for a logarithmically regular pole, using ordinary D-jets."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys

from flint import fmpq as Q, fmpq_mpoly_ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X75"))
from alt1_faces import raw, PARAMS


def build(eliminate_spin=False):
    names=([f"x{j}" for j in range(8)] + [f"l{j}" for j in range(8)] +
           [f"z{j}" for j in range(8)] + sorted(PARAMS))
    ring=fmpq_mpoly_ctx.get(tuple(names))
    g=dict(zip(names,ring.gens()))
    x,l,z=g["x0"],g["l0"],g["z0"]
    zero=ring.constant(0)
    rhs={names.index(k+str(j)):g[k+str(j+1)] for k in ("x","l","z") for j in range(7)}
    def add(f,i,a):
        f[i]=f.get(i,zero)+a
    def product(f,h):
        ans={}
        for i,a in f.items():
            for j,b in h.items():add(ans,i+j,a*b)
        return {i:c for i,c in ans.items() if c}
    def deriv(f):
        return {i:sum((p.derivative(k)*v for k,v in rhs.items()),zero)-i*l*p/2 for i,p in f.items()}
    env={}
    for key,sgn in (("Q",1),("Qb",-1)):
        # beta=1, T=1/sqrt(k), z=(Dx-h+x^2)/T^2 if eliminating spin.
        if eliminate_spin:
            init={-2:g["x1"]-g["hF"]+x*x}
        else:
            init={0:z}
        q={0:(2*x-l)/4,2:ring.constant(sgn)/4}
        twist={2:ring.constant(sgn)}
        for i,a in init.items():
            add(q,i,sgn*a/4);add(twist,i,-sgn*a)
        for j in range(7):
            env[key+str(j)]=q
            if j==6:break
            dq=deriv(q)
            for i,a in product(twist,q).items():add(dq,i,a)
            q={i:a for i,a in dq.items() if a}
    @lru_cache(None)
    def qprod(keys):
        if not keys: return {0:ring.constant(1)}
        return product(qprod(keys[:-1]),env[keys[-1]])
    def row(key):
        grouped=defaultdict(lambda:zero)
        for (kp,xp,bp,mon),c in raw(key).items():
            pref=Q(c.numerator,c.denominator)*x**xp
            qq=[]
            for v,e in mon:
                if v=="I":pref*=(-1)**(e//2)
                elif v in PARAMS:pref*=g[v]**e
                else:qq.extend([v]*e)
            grouped[kp,tuple(sorted(qq))]+=pref
        powers={}
        for (kp,qq),p in grouped.items():
            for j,a in qprod(qq).items(): add(powers,j-kp,a*p)
        return {i:p for i,p in powers.items() if p}
    return ring,g,row


def main():
    import sympy as s

    ring,g,row=build(True)
    d=row("C3")
    terms={(-i,sum(e[:8]),tuple(e)):v for i,f in d.items() for e,v in f.terms()}
    max_k=max(k[0] for k in terms)
    max_x=max(k[1] for k in terms)
    joint=ring.from_dict({k[2]:c for k,c in terms.items() if k[:2]==(max_k,max_x)})
    assert (max_k,max_x)==(6,6) and joint==-g["x0"]**6/4
    print("Eliminating z, C3 has joint maximum -T^(-6) x^6/4 over bounded ell-jets.",flush=True)

    del d,terms,row
    ring,g,row=build(False)
    names=list(g)
    X,h,B,L,p=s.symbols("X h B L p")
    xx=s.symbols("x0:8")
    ll=s.symbols("l0:8")
    zz=s.symbols("z0:8")
    dmap=dict(zip(names,(*xx,*ll,*zz,*(s.Symbol(k) for k in sorted(PARAMS)))))
    fields={}
    slow={}
    for key in ("C3","L4_W11","W30","W31"):
        terms=row(key)
        layers=defaultdict(dict)
        for i,f in terms.items():
            for ex,c in f.terms():
                layers[i,sum(ex[16:24])][tuple(ex)]=c
        # The weight of a layer is i-w*j, with z of order T^(-w).
        def faces(w):
            low=min(i-w*j for i,j in layers)
            return {k for k in layers if k[0]-w*k[1]==low}
        mid=faces(Q(3,2))
        assert len(mid)==1 and mid==faces(Q(1))&faces(Q(2))
        dm=next(iter(mid))[1]
        def to_sympy(face):
            f=ring.from_dict(layers[face])
            out=0
            for ex,coef in f.terms():
                term=s.Rational(int(coef.p),int(coef.q))
                for j,k in enumerate(names):
                    if ex[j]:term*=dmap[k]**ex[j]
                out+=term
            return out
        lower=faces(Q(1,2))
        assert len(lower)==1 and lower==faces(Q(0))&faces(Q(1))
        slow[key]=to_sympy(next(iter(lower)))
        # Substitute normalized z-jets s_j = (D^j z)/z, with s_0=1.
        # On w=2 the amplitude B=z/k enters the extra terms.
        fields[key]=sum(B**(j-dm)*to_sympy((i,j)) for i,j in faces(Q(2))).subs(zz[0],1)
        assert fields[key].subs(B,0)==to_sympy(next(iter(mid))).subs(zz[0],1)
        print(key,"interior layer",next(iter(mid)),"critical layers",sorted(faces(Q(2))),flush=True)

    # At a sub-square-root spin pole the homogeneous part in spin is the
    # ordinary bounded-spin top with its constants discarded.
    base={xx[0]:X,xx[1]:h-X**2,ll[0]:2*X,ll[1]:2*(h-X**2),s.Symbol("hF"):h}
    assert s.factor(slow["L4_W11"].subs(base)-(X*zz[1]-zz[2]))==0
    combined=s.factor(slow["W30"]-s.Rational(35,4)*slow["L4_W11"])
    assert s.factor(combined-(-8*xx[0]**2+10*xx[0]*ll[0]-3*ll[0]**2)*zz[0])==0
    print("0<w<1 trace at L=2X is X z1-z2. Mixed sum minus 35/4 trace is",combined,flush=True)

    # The four leading rows keep their indicated homogeneity. It suffices to
    # test h=1,0 after constant rescaling, with B,h weight 2, X,L,p weight 1.
    weights={s.Symbol("hF"):2,B:2,**{v:j+1 for j,v in enumerate(xx)},
             **{v:j+1 for j,v in enumerate(ll)},**{v:j for j,v in enumerate(zz)}}
    for n,f in fields.items():
        variables=tuple(sorted(f.free_symbols,key=str))
        assert all(v in weights for v in variables)
        assert len({sum(weights[v]*e for v,e in zip(variables,es))
                    for es,c in s.Poly(f,*variables).terms()})==1
    C=-4*fields["C3"]
    W=2*fields["L4_W11"]
    assert s.factor((C-W).subs({xx[0]:X,zz[1]:p,s.Symbol("hF"):h})-
                    (13*X*p-5*X**2+h+5*B))==0
    pp=(5*X**2-h-5*B)/(13*X)
    dx=h-X**2+B
    derivative=lambda y:s.factor(s.diff(y,X)*dx+s.diff(y,B)*B*(pp-L))
    c=s.factor(C.subs({xx[0]:X,ll[0]:L,zz[1]:pp,zz[2]:derivative(pp)+pp**2,s.Symbol("hF"):h}))
    den=40*B-7*X**2+4*h
    assert s.factor(c.diff(L)-den/(13*X))==0
    special=s.factor(c.subs(B,(7*X**2-4*h)/40))
    print("Exceptional C3 when speed pivot vanishes",special,flush=True)
    assert s.factor(special*6760*X**2-(6265*X**4-2168*X**2*h+976*h**2))==0
    assert s.factor((6265*X**4-2168*X**2*h+976*h**2).subs(h,s.Rational(11,12)*X**2))!=0
    speed=s.factor(s.solve(c,L)[0])
    D=lambda y:s.factor(s.diff(y,X)*dx+s.diff(y,B)*B*(pp-speed))
    profile=s.Symbol("hF")
    val={xx[0]:X,ll[0]:speed,zz[1]:pp,profile:h}
    for j in range(1,3):
        val[xx[j]]=D(val[xx[j-1]])
        val[ll[j]]=D(val[ll[j-1]])
    for j in range(2,4):
        val[zz[j]]=s.factor(D(val[zz[j-1]])+pp*val[zz[j-1]])
    a,b=(s.factor(fields[k].subs(val)) for k in ("W30","W31"))
    assert a.free_symbols|b.free_symbols<={X,h,B}
    interior=s.factor(a.subs(B,0))
    assert s.factor(interior.subs(h,X**2))==-s.Rational(1110,169)*X**2
    assert s.factor(interior.subs(h,0))==-s.Rational(540,169)*X**2
    print("1<w<2 mixed sum",interior,flush=True)
    fa,fb=[s.fraction(v)[0] for v in (a,b)]
    for H in (1,0):
        f=fa.subs(h,H);g0=fb.subs(h,H)
        res=s.resultant(f,g0,B)
        res1=s.resultant(f,s.fraction(D(fa).subs(h,H).factor())[0],B)
        gcd=s.Poly(s.gcd(res,res1),X).monic().as_expr()
        assert gcd==(X**2 if H else X**20)
        print("w=2 h",H,"gcd of mixed resultants",gcd,flush=True)
    print("EXIT 0")


if __name__=="__main__":
    main()
