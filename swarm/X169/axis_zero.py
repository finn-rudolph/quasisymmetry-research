"""Signed pressure harmonic at 2 D1-D2, exact algebra in the moving frame."""
import sympy as s
from itertools import product
d,W,e,V,X,Y,L,Lp,t=s.symbols("d W e V X Y la lp t")
h=(W-d)/4
g=(V-e)/10
v=2*h+d
w=2*g+e/2
T=(1-L)*W*d+d*d
U=L*W*W+5*W*d+5*d*d
def prime(f):
    vals=(-d-L*W,2*d+(1-L)*W,-2*e-L*V,6*e+(2-L)*V,Y-3*X+t*T,(3-L)*Y-5*X+t*U,-2*t,Lp)
    return s.expand(sum(a*f.diff(z) for a,z in zip(vals,(d,W,e,V,X,Y,t,L))))
def mode(n,k,H,K):
    return {'n':n,'k':k,'h':H,'l':K,
            'A':prime(H)-H, 'B':k*H-K,'C':prime(K)-K,'D':H-k*K,
            'u':-(1+n*n)*H-2*n*K,'v':(1+n*n)*K+2*n*H}
def pair(a,b):
    H=-a['h']*b['h']+a['l']*b['l']-a['k']*(a['h']*b['l']-a['l']*b['h'])
    # <Y_a cross dtheta Y_b> = ha hb - la lb + k_b*(la hb-ha lb) ; kb=-ka
    R=a['A']*b['u']+a['C']*b['v']+b['A']*a['u']+b['C']*a['v']
    S=-a['B']*b['u']+a['D']*b['v']-b['B']*a['u']+b['D']*a['v']
    D=-a['A']*b['D']-a['B']*b['C']-b['A']*a['D']-b['B']*a['C']
    return t*s.Matrix([H,R,S,D])
a=mode(1,1,h,prime(h))
b=mode(-1,-2,g,-prime(g)/2)
H0=-2*t*v*w
L0=pair(a,b)[3]-prime(H0)
c=mode(0,-1,H0,L0)
L11=(Y-3*X+2*t*v*d)/2
z=mode(2,2,X,L11)
H,R,S,D=map(s.expand,pair(a,c)+pair(z,b))
if __name__=='__main__':
    print("L0",s.factor(L0),"L11",s.factor(L11))
    print("check area",s.factor(prime(H)-D))
    B=s.expand(prime(H)-3*H-2*S-R)
    print("H",s.factor(H))
    print("RHS",B)
    print("lambda prime",B.coeff(Lp))
    monoms=[u*w*t for u,w in product((X,Y),(e,V))]+[u*w*t**2 for u,w in product((d*d,d*W,W*W),(e,V))]
    Q=s.symbols("q:"+str(len(monoms)))
    F=L*B.coeff(Lp)+sum(k*m for k,m in zip(Q,monoms))
    diff=s.expand(B-prime(F)-L*F)
    print('target',diff.subs(dict.fromkeys(Q,0)))
    poly=s.Poly(diff,d,W,e,V,X,Y,L,Lp,t)
    assert s.expand(prime(H)-D)==0
    print('solutions',s.solve(poly.coeffs(),Q))
    M,b=s.linear_eq_to_matrix(poly.coeffs(),Q)
    print('obstructions',M.rank(),M.row_join(b).rank())
    print(list(zip(poly.monoms(),poly.coeffs())))

