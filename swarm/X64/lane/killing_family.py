"""Dimension of the Killing control at fixed seven constants, allowing all nonzero W."""
import argparse
from r4_mod import Model
from verify_r4 import load_terms
from flint import nmod_mpoly_ctx


def equations(p,pr,i):
    ctx=nmod_mpoly_ctx.get(('a','b','t'),modulus=p)
    a,b,t=ctx.gens()
    v=b-a
    C=(pr['hF']-a*a)*pow(2,-1,p)
    D=(b*b-pr['hF'])*pow(2,-1,p)
    L=a*v-2*C
    # For each symbol use numerator, denominator power of v, Laurent power of t.
    env={'K0':(1,0,0),'Kb0':(1,0,-1),'g0':(a,0,0),'gb0':(b,0,-1),
         'u0':(1,0,0),'ub0':(1,0,1),'I':(i,0,0),**{s:(n,0,0) for s,n in pr.items()}}
    for j in range(4):
        env['Q'+str(j)]=(C*(2*L)**j,j+1,1)
        env['Qb'+str(j)]=(D*(-2*L)**j,j+1,-1)
    res=[]
    for label in ('C3','w11'):
        terms=[]
        for coeff,factors in load_terms(label,p):
            base=ctx.constant(coeff%p); vd=0; td=0
            for name,ex in factors:
                n,d,powt=env[name]
                base*=n**ex;vd+=d*ex;td+=powt*ex
            terms.append((base,vd,td))
        top=max(x[1] for x in terms);bot=min(x[2] for x in terms)
        f=sum((base*v**(top-k)*t**(j-bot) for base,k,j in terms),ctx.constant(0))
        for unit in (t,v,C,D):
            while f and not f%unit:
                f//=unit
        assert f
        res.append(f)
    return res


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--seed',type=int,default=64)
    args=ap.parse_args();m=Model(args.prime,args.seed)
    f,g=equations(m.p,m.params,m.i)
    print('fixed seven',m.params,'degrees/terms',[(z.total_degree(),z.degrees(),len(z)) for z in (f,g)])
    h=f.gcd(g)
    print('gcd',h)
    assert h.is_constant()


if __name__=='__main__':
    main()
