"""Referee test of W against the unshifted X153 vector field.
Obtain the proposed U coefficients by difference, check without solving for U."""
import sys
sys.path.insert(0, 'swarm/X152')
from clockP import generate
from quadraticP import build
from end2 import Lift
from swarm.X153.review.sections import substitute

N=11
G=generate(N)
T=build(N)
assert T.xs==G.xs and G.C0==T.C0
L=Lift('u')
L.lift()
substitute(L,L.FF,[(L.R0,G.red),(L.N0,G.NR)],G,2)
z=G.zero
def conv(a,b):
    return [sum((a[j]*b[i-j] for j in range(i+1)),z) for i in range(N+1)]
def section(f):
    return f.compose(*(G.C0 if j=='C' else G.g[j] for j in G.names))
def col(k):
    return [G.one*dict(b=2,v=1).get(k,0)]+list(map(section,G.xs[k][1:]))
a,x=col('a'),col('x')
bt=conv(col('b'),col('v'))
U=[(t-r)/2 for t,r in zip(T.red,G.red)]
assert not any(U[:4]) and U[4]==T.top and U[4]
# (delta - 2 + x + 5a - 3bt) U = 0
check=conv([e+5*f-3*g for e,f,g in zip(x,a,bt)],U)
assert all((2*i-2)*u+check[i]==z for i,u in enumerate(U))
tmp=conv([e-f for e,f in zip(a,bt)],U)
assert all(15*(t-r)==4*(j-2*u) for t,r,j,u in zip(T.NR,G.NR,tmp,U))
assert not T.red[4]
full=[f.compose(*(T.extra[1] if j=='W' else T.g[j] for j in T.names)) for f in T.red+T.NR]
assert T.F[:4]==full[:4] and T.F[5:]==full[5:] and T.F[4]*T.g['X']==full[5]
print('W both source terms, evolution, substitutions and guarded division through',N,'PASS')
