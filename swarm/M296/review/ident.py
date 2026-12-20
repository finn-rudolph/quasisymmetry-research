"""Referee check of M296 result section 2 (identities), written from frame.md's definitions only.
E=[[1/k,0],[k s,k]], M=E^T E, L=J diag(h,b), S=(DM+L^T M+ML)/2, G=-det S, F=tr(diag(b,h)M),
tilt Ds=-h-b s^2-2Y/K+b/K^2, p=Dlog k+X, X=-b s.  Exact sympy on arbitrary smooth k(l), s(l)."""
import sympy as sp
l=sp.Symbol('l',real=True)
k=sp.Function('k',positive=True)(l); s=sp.Function('s',real=True)(l)
h,b,n=sp.symbols('h b n',real=True)
K=k**2
J=sp.Matrix([[0,-1],[1,0]])
E=sp.Matrix([[1/k,0],[k*s,k]])
M=sp.simplify(E.T*E)
L=J*sp.diag(h,b)
# Y from the tilt equation
Y=sp.solve(sp.Eq(sp.diff(s,l),-h-b*s**2-2*sp.Symbol('Yv')/K+b/K**2),sp.Symbol('Yv'))[0]
X=-b*s; p=sp.diff(k,l)/k+X
G=p**2+Y**2
S=(sp.diff(M,l)+L.T*M+M*L)/2
print('det M = 1:',sp.simplify(M.det()-1)==0)
print('-det S = p^2+Y^2 (tilt used):',sp.simplify(-S.det()-G)==0)
F=(sp.diag(b,h)*M).trace()
print('F = b/K+K(b s^2+h):',sp.simplify(F-(b/K+K*(b*s**2+h)))==0)
DM=sp.diff(M,l); Q=L.T*M+M*L
Lam=-DM.det(); Pt=(DM.adjugate()*Q).trace()
print('4G = Lambda + (F^2-4bh) - P:',sp.simplify(4*G-(Lam+F**2-4*b*h-Pt))==0)
# V: (h,b)=(0,1).  xi=z/F, eta=1/F, z=K X
sub={h:0,b:1}
FV=F.subs(sub); XV=X.subs(sub); GV=G.subs(sub)
xi=K*XV/FV; eta=1/FV
lhs=sp.simplify(4*GV/FV**2); rhs=(1+sp.diff(xi,l))**2+sp.diff(eta,l)**2
print('V: 4G/F^2 = (1+D xi)^2+(D eta)^2:',sp.simplify(lhs-rhs)==0)
# omega = 1/conj(w), w = X + i/K
w=XV+sp.I/K
print('V: xi+i eta = 1/conj(w):',sp.simplify(xi+sp.I*eta-1/sp.conjugate(w))==0)
# half-plane form of tilt+curvature: Dw = w^2 - 2 i Im(w) zeta, zeta=p+iY
zeta=p.subs(sub)+sp.I*Y.subs(sub)
print('V: Dw = w^2 - 2i Im(w) zeta:',sp.simplify(sp.diff(w,l)-(w**2-2*sp.I*(1/K)*zeta))==0)
# Definite: (h,b)=(n,n); P = (F^2-4n^2) D phi / n, phi = arg(M11-M22 + 2i M12)
subd={h:n,b:n}
Md=M; FD=F.subs(subd)
a1=Md[0,0]-Md[1,1]; a2=2*Md[0,1]
Dphi=(a1*sp.diff(a2,l)-a2*sp.diff(a1,l))/(a1**2+a2**2)
PD=Pt.subs(subd)
print('definite: P = (F^2-4n^2) Dphi/n:',sp.simplify(PD-(FD**2-4*n**2)*Dphi/n)==0)
print('definite: F^2-4n^2 = n^2 |(M11-M22,2M12)|^2 :',sp.simplify(FD**2-4*n**2-n**2*(a1**2+a2**2))==0)
# DF/2 = a p + 2 X Y, a = F-2b/K  (frame.md)
a=F-2*b/K
print('DF/2 = a p + 2XY:',sp.simplify(sp.diff(F,l)/2-(a*p+2*X*Y))==0)
