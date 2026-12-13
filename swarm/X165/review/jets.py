"""Weights and Taylor coefficient extraction in a ring with unique labels."""
import sys
from flint import fmpq as Q, fmpq_mpoly_ctx
sys.path.insert(0,'swarm/X161/review')
import disk

aux='z J E d0 B R S alpha small X1 X2 T U1 U2 V1 v eps'.split()
names=aux+disk.names
assert len(set(names))==len(names)
ctx=fmpq_mpoly_ctx.get(names)
g=dict(zip(names,ctx.gens()))
z,J,E,d0,B,R,S,alpha,small,X1,X2,T,U1,U2,V1,v,eps=(g[a] for a in aux)
n,h,L=g['n'],g['h'],g['L']
one,zero=ctx.constant(1),ctx.constant(0)
rules=[]
def red(f):
    for q in rules+[J**2+1,n*h-1]:
        f%=q
    return f
def sub(f,**vals):
    return red(f.compose(*(vals.get(a,g[a]) for a in names)))
def coeff(f,var,i):
    for j in range(1,i+1):
        f=f.derivative(var)/j
    return f.subs({var:0})
def monomials(f):
    for ex,c in f.to_dict().items():
        yield c,{a:i for a,i in zip(names,ex) if i}
def prod(factors):
    f=one
    for v in factors:f=red(f*v)
    return f
def get_profiles():
    return dict(pp=2+2*E-2*g['b20']-d0,b02=g['b20']+E)
def pull(poly,wt,cap,env,through,square=Q(1)):
    out=zero
    for c,m in monomials(poly):
        deg=cap-sum(wt.get(key,0)*j for key,j in m.items())
        assert deg>=0
        if deg>through:continue
        kexp=m.get('k',0)-m.get('L',0)
        assert kexp%2==0
        out+=c*z**deg*square**(-kexp//2)*prod(env.get(key,g[key])**j for key,j in m.items())
    return red(out)
def build():
    vals=[g[a] for a in disk.names]
    return {key:f.compose(*vals,ctx=ctx) for key,f in disk.combinations(disk.disk()).items()}
