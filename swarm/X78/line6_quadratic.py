"""Exact guarded elimination of the spin from the SL pencil using the quadratic D Xi."""
import sys
from line6_reduce import originals,stats
from random import Random
from flint import nmod_mpoly_ctx

def run(p):
    R,polys,gs,divs=originals(p)
    S=nmod_mpoly_ctx.get(('a','u','v','y'),modulus=p,ordering='degrevlex')
    def coeffs(f):
        parts=[{} for _ in range(f.degrees()[3]+1)]
        for e,c in f.terms():parts[e[3]][e[:3]+e[4:]]=c
        return [S.from_dict(d) for d in parts]
    q=coeffs(polys['X']);assert len(q)==3
    y=S.gens()[-1];a=S.gens()[0];t=7633
    rng=Random(79231);root=rng.randrange(1,65000);slope=rng.randrange(1,65000)
    guard=y*(y-root)*(21788-a*a-2*t*y)*(21788-(a+t)**2+2*t*slope*(y-root))
    lam=q[2]
    print('spin quadratic leading coefficient',lam.factor(),flush=True)
    print('spin discriminant degree/terms',stats(q[1]**2-4*q[0]*lam),flush=True)
    # Unit on the open first chart; complementary cases lambda=0 are kept explicit.
    chart=guard*lam
    def remove(fs,chart):
        while True:
            shared=chart
            for f in fs:
                shared=shared.gcd(f)
                if shared.is_constant():return fs
            fs=[f//shared for f in fs]
    linear={}
    for name in ('L','U','V','Psi','Nu','Nv'):
        co=coeffs(polys[name])
        while len(co)>2:
            top=co.pop();co=[lam*f for f in co]
            co[-1]-=q[1]*top;co[-2]-=q[0]*top
        linear[name]=remove(co,chart)
        print('linearized',name,[stats(f) for f in linear[name]],flush=True)
    choose=min(linear,key=lambda k:max(f.total_degree() for f in linear[k]));B,A=linear[choose]
    print('chosen spin pivot',choose,stats(A),flush=True)
    chart=chart*A
    reduced={'X':remove([q[0]*A*A-q[1]*A*B+q[2]*B*B],chart)[0]}
    for name,(b,a) in linear.items():
        if name!=choose:reduced[name]=remove([A*b-B*a],chart)[0]
    print('conditional four-variable row sizes',[(k,stats(f)) for k,f in reduced.items()],flush=True)

if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 65537)
