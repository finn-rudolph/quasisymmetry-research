"""Uniform bound for the exceptional W fibres at fixed seven parameters."""
from flint import fmpq_mpoly_ctx,nmod_poly
from universal_r4 import universal
from r4_mod import PARAM,Model


def main():
    m=Model();p=m.p
    ring,eq=universal()
    par=fmpq_mpoly_ctx.get(PARAM+('delta',))
    gcd=None;degree_preserved=False
    for pt in ((1,2,3,4,5,6),(2,1,4,3,6,5),(1,0,2,1,3,5)):
        fixed=dict(zip(m.names[:6],pt))
        cs=[f.subs(fixed).project_to_context(par) for row in eq[:2] for f in row]
        C,B,A,F,E,D=cs
        r=(A*F-C*D)**2-(A*E-B*D)*(B*F-C*E)
        lo=r.term_content().degrees()[-1]
        if lo:r//=par.gen(7)**lo
        coeffs=[0]*(r.degrees()[-1]+1)
        for e,q in r.terms():
            cf=int(q.p)*pow(int(q.q),-1,p)%p
            for x,powx in zip(m.params.values(),e[:7]):
                cf=cf*pow(x,powx,p)%p
            coeffs[e[-1]]=(coeffs[e[-1]]+cf)%p
        f=nmod_poly(coeffs,p)
        degree_preserved|=f.degree()==r.degrees()[-1]
        gcd=f if gcd is None else gcd.gcd(f)
        print('state',pt,'removed delta power',lo,'degrees universal / mod p',r.degrees()[-1],f.degree(),
              'gcd degree',gcd.degree(),flush=True)
        if gcd.degree()==0 and degree_preserved:
            print('all nonzero delta covered; primitive first resultant never identically zero in state')
            return
    raise AssertionError('no uniform bound')


if __name__=='__main__':
    main()
