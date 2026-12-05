"""Quotient the arclength residue field by its scaling before elimination."""
import argparse
from pathlib import Path
import sympy as sp
from qslib import singular

ap=argparse.ArgumentParser()
ap.add_argument('branch',choices=['F','G','constant'])
ap.add_argument('--show',action='store_true')
ap.add_argument('--prime',type=int,default=0)
a=ap.parse_args()
X,B,L,P,u,v,du,dv=sp.symbols('X B L P u v du dv')
l,p,H=sp.symbols('l p H')
state=(B,l,p,H)
source={k:sp.sympify(e) for k,e in (line.split('|') for line in Path('swarm/X83/brief/vwall_faces.txt').read_text().splitlines())}
W,M=(source[k] for k in ('L4_W11','W30'))
fu,fv=next(iter(sp.linsolve((W,M),(u,v))))
def scaled(f,d):
    # f/X^d is a rational function of H=1/X^2 after scaling.
    g=sp.cancel(f.subs({L:X*l,P:X*p})/X**d)
    n,den=g.as_numer_denom()
    ans=sp.cancel(n.subs(X,1/sp.sqrt(H))/den.subs(X,1/sp.sqrt(H)))
    assert not ans.has(sp.sqrt(H),X),ans
    return ans
U,V=scaled(fu,2),scaled(fv,2)
A=[B*(2*p-l),U-l*(H-1),V-p*(H-1),-2*H*(H-1)]
def D(g): return sp.cancel(sum(f*sp.diff(g,z) for z,f in zip(state,A)))
# At homogeneous weight d, D0(X^d g)/X^(d+1)=(D + d (H-1))g.
def wt(g,d): return sp.cancel(D(g)+d*(H-1)*g)
def fn(f,d):
    # Homogenize each jet of L,P before the substitution.
    uv, vv, ud, vd=sp.symbols('uv vv ud vd')
    g=f.xreplace({u:X**2*uv,v:X**2*vv,du:X**3*ud,dv:X**3*vd})
    return sp.cancel(scaled(g,d).xreplace({uv:U,vv:V,ud:wt(U,2),vd:wt(V,2)}))
N=fn(source['W31'],3)
factors=sp.factor_list(sp.fraction(N)[0])[1]
F,G=[f for f,e in sorted(factors,key=lambda k:sp.Poly(k[0],*state).total_degree()) if f.has(l,p)]
omF,omG,hFF=sp.symbols('omF omG hFF')
q=fn(source['C3'].subs({omF:0,omG:0,hFF:0}),2)
print('N factors:',F,'; G degree in H:',sp.degree(G,H),'coefficient of H:',sp.factor(G.coeff(H)),flush=True)
def on_chart(g,sub): return sp.factor(sp.cancel(g.subs(sub)))
def numerator(g): return sp.fraction(sp.cancel(g))[0]
if a.branch=="constant":
    const={p:l/2}
    g=numerator(on_chart(2*V-U,const))
    fld=on_chart(A[1],const)
    def deriv(f): return sp.cancel(fld*sp.diff(f,l)-2*H*(H-1)*sp.diff(f,H))
    other=[numerator(deriv(g)),numerator(on_chart(N,const))]
    bs=[]
    for f in other:
        elim=sp.resultant(g,f,l)
        bs.extend(sp.Poly(elim,H).all_coeffs())
    condition=sp.factor(sp.gcd_list(bs))
    print("constant amplitude: gcd of all H coefficients",condition)
    assert all(sp.rem(B*(B-1)*(B-4),fac,B)==0 for fac,e in sp.factor_list(condition)[1]) and condition!=0
    print("no constant amplitude off the guard")
    raise SystemExit(0)
if a.branch=='F':
    sub={p:sp.solve(F,p)[0]}
    q=on_chart(q,sub)
    var=(B,l,H)
    field=[on_chart(A[i],sub) for i in (0,1,3)]
    def deriv(g): return sp.cancel(sum(f*sp.diff(g,z) for z,f in zip(var,field)))
    # q(X) = X^2 q. Normalize its X-derivatives to weights 1,0,-1.
    cur=q
    for d in (2,1,0):
        cur=sp.factor(d*cur+deriv(cur)/(H-1))
    main=numerator(cur)
    print('q/X^2',q,'field',field,flush=True)
    print('Q3 factors',[(str(f) if sp.Poly(f,*var).total_degree()<5 else 'deg '+str(sp.Poly(f,*var).total_degree()),e) for f,e in sp.factor_list(main)[1]],flush=True)
    base=[main]
    gd=B*(B-1)*(B-4)*H*(H-1)
else:
    # The G equation is affine in the weight-two ratio H.
    co=sp.factor(sp.diff(G,H))
    if a.show: print('G0',sp.collect(G.subs(H,0),[p,l]));print('co',co)
    sub={H:sp.cancel(-G.subs(H,0)/co)}
    var=(B,l,p)
    field=[on_chart(A[i],sub) for i in (0,1,2)]
    tangent=on_chart(D(G),sub)
    q1=sp.cancel(2*q+D(q)/(H-1))
    # H43 uses q(X) and d q/dX, after eliminating hFF,omG,omF.
    q0s,q1s=sp.symbols('q0s q1s')
    f=sp.expand(source['H43'].subs({hFF:X**2*(q0s-q1s),omF:0,omG:X*q1s/2}))
    hh=on_chart(fn(f,3).subs({q0s:q,q1s:q1}),sub)
    gd=numerator(B*(B-1)*(B-4)*co)*numerator(sub[H])*numerator(sub[H]-1)
    base=[numerator(tangent),numerator(hh)]
    print('tangency factors',[(f if sp.Poly(f,*var).total_degree()<3 else sp.Poly(f,*var).total_degree(),e) for f,e in sp.factor_list(base[0])[1]],flush=True)
    print('H43 factors',[(f if sp.Poly(f,*var).total_degree()<3 else sp.Poly(f,*var).total_degree(),e) for f,e in sp.factor_list(base[1])[1]],flush=True)
if a.show: raise SystemExit(0)
from wall_resultants import check
check(var,field,base,gd)
