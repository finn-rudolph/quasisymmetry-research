"""Check both transverse coefficients against direct Laurent arithmetic in the raw exports."""
from collections import defaultdict
from functools import lru_cache
from math import comb
from flint import fmpq as Q,nmod_poly
from wall_exceptional_jets import Jets
from pole_symbols import RESIDUALS,PARAMS

ROWS=('C3','L4_W11','W30','W31','H30','H31','H40','H41')


@lru_cache(None)
def parent_rows():
    from wall_order_one import rows
    return rows()[0]


def audit(B,R,p,ii):
    mod=lambda n,d=1:n*pow(d,-1,p)%p
    rat=lambda x:mod(int(x.numerator),int(x.denominator))
    def combine(*summands):
        out=defaultdict(int)
        for coeff,S in summands:
            for k,v in S.items():out[k]+=coeff*v
        return {k:v%p for k,v in out.items() if v%p}
    def prod(F,G):
        return combine(*[(v,{(a+k,b+j):y for (k,j),y in G.items()}) for (a,b),v in F.items()])
    shift=lambda F,j:{(k+j,n):v for (k,n),v in F.items()}
    beta,l1,z1,x1=11,7,13,3
    z0={1:1,4:2,9:3}[B]
    speed=rat(R)
    x={(0,1):1};ell={(0,0):speed,(1,0):l1};Z={(0,0):z0,(1,0):z1}
    z=shift(Z,-1)
    # Work in Fp[T,T^{-1},x]. Differentiate before specializing x=1+x1*T;
    # this allows all three initial first-jet coordinates to be arbitrary.
    Dx=combine((1,{(0,0):1}),(-1,prod(x,x)),(beta,shift(Z,1)))
    def D(F):
        te={(k,n):k*v for (k,n),v in F.items() if k}
        px={(k,n-1):n*v for (k,n),v in F.items() if n}
        return combine((-mod(1,2),prod(ell,te)),(1,prod(Dx,px)))
    profile={k:(17+i*7)%p for i,k in enumerate(sorted(PARAMS))};profile['hF']=1
    env={k:{(0,0):v} for k,v in profile.items()}
    env.update(I={(0,0):ii},K0={(-1,0):1},Kb0={(-1,0):1},u0={(1,0):1},ub0={(1,0):1},
        g0=shift(combine((1,x),(beta,{(2,0):1})),-1),gb0=shift(combine((1,x),(-beta,{(2,0):1})),-1))
    for base,sg in [('Q',1),('Qb',-1)]:
        q=combine((mod(1,4),combine((2,x),(-1,ell),(sg,z),(sg*beta,{(2,0):1}))))
        twist=combine((sg*beta,{(2,0):1}),(-sg,z))
        for j in range(7):
            env[base+str(j)]=q
            q=combine((1,D(q)),(1,prod(twist,q)))
    def specialize(F):
        result=defaultdict(int)
        for (k,n),v in F.items():
            for i in range(n+1):
                result[k+i]+=v*comb(n,i)*pow(x1,i,p)
        return {k:v%p for k,v in result.items() if v%p}
    env={k:specialize(f) for k,f in env.items()}
    packed={}
    for k,f in env.items():
        a=min(f) if f else 0;b=max(f) if f else 0
        packed[k]=(a,nmod_poly([f.get(i,0) for i in range(a,b+1)],p))
    @lru_cache(None)
    def monomial(vs):
        if not vs:return 0,nmod_poly([1],p)
        a,F=monomial(vs[:-1]);b,G=packed[vs[-1]]
        return a+b,F*G
    m=Jets(None if B==9 else B,R,1,{})
    vals={**profile,'b':beta,'invb':mod(1,beta),'x1_0':x1,'l1_0':l1,'z1_0':z1,'v':0,'amp':z0}
    coeffs=[]
    if B==9:
        from wall_exceptional import ROWS as full
        keys=full
        import sympy as sp
        data=parent_rows()
        # wall_order_one divides every first-order input by beta, and takes beta=1.
        divided={sp.Symbol(k):mod(v,beta) if k in ('x1_0','z1_0','l1_0') else v for k,v in vals.items()}
    else:
        keys=ROWS
    for key in keys:
        r0,r1=m.evalrow(key)
        def at(f):
            return sum(rat(v)*__import__('math').prod(pow(vals.get(k,0),j,p) for j,k in zip(e,m.ring.names()))
                       for e,v in f.terms())%p
        top,ls=m.harm.row(key);minimum=next(i for i,t in enumerate(ls) if t)-top
        expected=[at(r0),at(r1)]
        if key in ('C3','L4_W11'):
            src=[(1,RESIDUALS[key])]
        else:
            typ,n,v=key[0],int(key[1]),int(key[2])
            js=range(1,n) if typ=='W' else range(n+1)
            # Expand (1+y)^j (1-y)^(n-j) for the same real polarization.
            src=[(sum(comb(j,l)*comb(n-j,v-l)*(-1)**(v-l) for l in range(max(0,v-n+j),min(v,j)+1)),
                  RESIDUALS['L'+str(n+(2 if typ=='W' else 1))+'_'+typ+str(j)+str(n-j)]) for j in js]
        totals=[0,0];parities=set()
        for pol,terms in src:
            if pol==0:continue
            for num,den,mono in terms:
                parities.add(dict(mono).get('I',0)%2)
                origin,F=monomial(tuple(v for v,e in mono for _ in range(e)))
                for k in range(2):
                    j=minimum+k-origin
                    if 0<=j<len(F):totals[k]+=pol*mod(num,den)*int(F[j])
        assert len(parities)==1
        scale=pow(ii,parities.pop(),p)
        actual=[mod(t,scale) for t in totals]
        assert actual==expected,(B,R,key,actual,expected)
        if B==9:
            hers=[rat(data.get((key,j),sp.Integer(0)).subs(divided)) * pow(beta,j,p)%p for j in range(2)]
            assert actual==hers,(key,actual,hers)
        coeffs.extend(actual)
    print('raw and rescaled coefficients match',p,B,R,len(coeffs),coeffs,flush=True)


if __name__=='__main__':
    for p,ii in [(65537,256),(65521,24297)]:
        if ii*ii%p!=p-1:
            ii=next(i for i in range(1,p) if i*i%p==p-1)
        for B,R in [(1,Q(2)),(4,Q(2)),(4,Q(4,3)),(9,Q(2))]:
            audit(B,R,p,ii)
