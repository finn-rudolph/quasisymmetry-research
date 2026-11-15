"""Exact all-coefficient saturated top-image identity, no numerical rank inference."""
import pickle,time
import sympy as s
from reduced_top import *
obj=pickle.load(open('swarm/X6/runs/top_N6.pkl','rb')); T=obj['T']; N=6
z1=[N-1+i for i,m in enumerate(obj['lowerexp']) if m[2]==1]
z2=[N-1+i for i,m in enumerate(obj['lowerexp']) if m[2]==2]
R=T[:N-1,:N+4]; H=T.extract(z1,range(N+4)); Z=T.extract(z2,range(N+4))
W=R.col_join(H); u=p-t; v=q+r; ss=u*u+v*v
# Construct FH from four simple rational samples, then prove the resulting
# formula as a polynomial identity in ALL 18 coefficients below.
Fs=[]
for aa,bb,uu,vv in [(1,0,1,0),(1,0,0,1),(0,1,1,0),(0,1,0,1)]:
    sub={w:0 for w in params}
    sub.update({a:aa,b:bb,p:s.Rational(uu,2),t:-s.Rational(uu,2),q:s.Rational(vv,2),r:s.Rational(vv,2),c[5]:1,d[5]:2})
    F=Z.subs(sub)*W.subs(sub).inv()
    Fs.append(F[:,N-1:])
FH=(a*u*Fs[0]+a*v*Fs[1]+b*u*Fs[2]+b*v*Fs[3])/ss
# Right inverse of R on the chi columns. R(chi)= (a d_y-b d_x) Lap chi.
cs=[]
for k in range(N-1):
    g=x**k*y**(N-2-k)
    target=0; term=g
    for j in range(k+1):
        integ=term
        for h in range(j+1): integ=s.integrate(integ,y)
        target+=b**j/a**(j+1)*integ
        term=s.diff(term,x)
    ch=lapinv(target)
    vals=[s.Poly(ch,x,y).coeff_monomial(x**j*y**(N+1-j)) for j in range(N+2)]+[0,0]
    cs.append(vals)
Ri=s.Matrix(cs).T
assert (R*Ri-s.eye(N-1)).applyfunc(s.cancel)==s.zeros(N-1)
FR=((Z-FH*H)*Ri).applyfunc(s.cancel)
F=FR.row_join(FH)
assert (ss*(Z-F*W)).applyfunc(lambda e:s.cancel(e))==s.zeros(4,10)
print('PASS full symbolic graph identity Z=FR R+FH H, all 18 background coefficients',flush=True)
for val in F:
    assert s.denom(s.cancel(ss*val)).free_symbols==set(), s.factor(s.denom(val))
print('PASS denominators divide nonzero rational constants times shear norm squared',flush=True)
assert F.subs(b,0).applyfunc(s.cancel)==pickle.load(open('swarm/X6/runs/graph_aligned.pkl','rb')).applyfunc(s.cancel)
print('PASS independent aligned matrix inverse agrees',flush=True)
# Polynomial left-annihilator, for later use at sigma=0.
C=(-ss*FR).row_join(-ss*FH).row_join(ss*s.eye(4))
C=C.applyfunc(s.cancel)
with open('swarm/X6/runs/saturation.pkl','wb') as f: pickle.dump(dict(F=F,C=C,R=R,H=H,Z=Z,params=params),f)
for i in range(4):
    print('FH row',i,[s.factor(vv) for vv in FH.row(i)],flush=True)
print('FR maximum polynomial degree after multiplying by shear norm squared',max(s.Poly(s.cancel(ss*vv),*params).total_degree() for vv in FR))
