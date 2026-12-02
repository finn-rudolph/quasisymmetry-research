"""Characteristic-zero support certificates for the height proof; all eight parameters symbolic."""
from collections import defaultdict
from fractions import Fraction
from math import comb
import json
from flint import fmpq_mpoly_ctx,fmpq
from r4_mod import ROOT,STATE,INV,PARAM,QUOT


def universal():
    names=QUOT+PARAM+('delta',)
    ring=fmpq_mpoly_ctx.get(names)
    t,a,c,d,u,v,j,*rest=ring.gens()
    h=rest[0];delta=rest[-1]
    inv2=fmpq(1,2)
    data=json.loads((ROOT/'r4_exact.json').read_text())
    M=t*t*c*c*d*d
    def convert(key,shift,ifact=0):
        store=defaultdict(Fraction)
        for num,den,mon in data[key]:
            powers=defaultdict(int)
            for va,e in mon:
                if va in INV:
                    powers[INV[va]]-=e
                else:
                    powers[va]+=e
            k,l,g,b,q,db,uu,vv,jj=(powers[s] for s in STATE)
            # eta=i*j. Extra i for ImQQ3 gives a rational output.
            ie=(powers['I']-jj+ifact)%4
            assert ie in (0,2)
            coeff=Fraction(num if ie==0 else -num,den)
            for n in range(b+1):
                ex=(-l-b+q+uu-db-vv+n+shift[0],g+b-n,q+uu+jj+shift[1],
                    db+vv+jj+shift[2],uu,vv,jj,*[powers[s] for s in PARAM],n)
                assert min(ex)>=0
                store[ex]+=comb(b,n)*coeff
        return ring.from_dict({e:fmpq(v.numerator,v.denominator) for e,v in store.items() if v})
    B=a+delta*t-2*d
    A=a-2*c
    yq=convert('Q2',(1,1,2))
    yb=convert('Qb2',(3,2,1))
    f=convert('Xi',(0,1,1))
    field=[-M*t*(A+B),M*(h-a*a-2*delta*t*c),M*c*(u+B-A),M*d*(v+A-B),
           yq-M*u*u,yb-M*v*v,
           (v*yq-u*yb)*inv2+convert('ImQQ3',(2,1,1),1)-M*j*(u+v)]
    den=[0,1,1]
    idx=(0,2,3)
    eq=[]
    for k in range(1,4):
        corr=sum((e*(field[i]//ring.gen(i)) for e,i in zip(den,idx)),ring.constant(0))
        f=sum((f.derivative(i)*y for i,y in enumerate(field)),ring.constant(0))-corr*f
        den=[x+2 for x in den]
        shift=f.term_content().degrees()
        assert all(not s or i in idx for i,s in enumerate(shift))
        primitive=f//ring.term(exp_vec=shift)
        blocks=[{} for _ in range(1+primitive.degrees()[6])]
        for e,coeff in primitive.terms():
            ex=list(e);ex[6]=0
            blocks[e[6]][tuple(ex)]=coeff
        eq.append([ring.from_dict(block) for block in blocks])
        print('order',k,'universal terms',len(f),'content exponents',shift[:7],flush=True)
    return ring,eq


def main():
    ring,eq=universal()
    C,B,A=eq[0];F,E,D=eq[1]
    def degree(f):return max(sum(e[:7]) for e,co in f.terms())
    assert [degree(f) for f in (A,B,C,D,E,F)]==[10,12,14,14,16,18]
    unit=[f.term_content().degrees() for f in (A,B,C,D,E,F)]
    assert [[r[i] for i in (0,2,3)] for r in unit]==[[2]*3,[1]*3,[0]*3,[2]*3,[1]*3,[0]*3]
    def chop(f,idx,lim):
        return ring.from_dict({e:c for e,c in f.terms() if e[idx]<lim})
    # To check divisibility by c^6,d^6 one needs only the bottom two
    # coefficient layers after removal of the obvious fourth power.
    for idx in (2,3):
        blocks=[]
        for f,k in zip((A,B,C,D,E,F),(2,1,0,2,1,0)):
            blocks.append(chop(f//ring.gen(idx)**k,idx,2))
        a,b,c,d,e,f=blocks
        p=chop(a*f-c*d,idx,2)
        q=chop(a*e-b*d,idx,2)
        r=chop(b*f-c*e,idx,2)
        assert not chop(p*p-q*r,idx,2)
    print('universal primitive R12 total state degree <= 40; divisible monomial t^4 c^6 d^6',flush=True)
    # Infinite-fibre specialization: T normalized by its state monomial.
    T=eq[2][-1]
    tc=T.term_content().degrees()
    T=T//ring.term(exp_vec=tc)
    assert all(not e[i] for e,_ in T.terms() for i in (1,4,5,6))
    au=A.derivative(4)
    assert len(au)==1 and not (A-au*ring.gen(4)).derivative(4)
    print('universal Au',au,'normalized T',T,'T state degree',degree(T))
    # Check that reductions in the actual large-prime run preserve all needed
    # state contents/degrees, including the degree of normalized T.
    from r4_mod import Model
    m=Model();fp,den=m.num0,m.den0
    eta=pow(m.i,-1,m.p)
    for row in eq:
        fp,den=m.prolong(fp,den)
        modf=fp//fp.term_content()
        coeffs={}
        constants=list(m.params.values())+[m.delta]
        for k,cf in enumerate(row):
            for e,co in cf.terms():
                value=int(co.p)*pow(int(co.q),-1,m.p)%m.p
                for n,power in zip(constants,e[7:]):
                    value=value*pow(n,power,m.p)%m.p
                ix=tuple(e[:6])+(k,)
                coeffs[ix]=coeffs.get(ix,0)+value
        lhs=m.ctx.from_dict({e:v%m.p for e,v in coeffs.items() if v%m.p})
        rhs=m.ctx.from_dict({e:int(v)*pow(eta,e[6],m.p)%m.p for e,v in modf.terms()})
        assert lhs==rhs
    support={}
    for e,co in T.terms():
        value=int(co.p)*pow(int(co.q),-1,m.p)%m.p
        for n,w in zip(constants,e[7:]):value=value*pow(n,w,m.p)%m.p
        key=tuple(e[:7]);support[key]=(support.get(key,0)+value)%m.p
    s=[e for e,v in support.items() if v]
    assert max(map(sum,s))==degree(T)
    assert all(min(e[i] for e in s)==0 for i in (0,2,3))
    print('all three polynomials specialize term for term; T degree and torus primitivity preserved')


if __name__=='__main__':
    main()
