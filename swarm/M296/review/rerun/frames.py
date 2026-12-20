"""M296: exact checks (sympy) of the frame identities used in result.md, gauge V (h=0,b=1).
K>0, r=1/K, X, p, Y free; D K = 2K(p-X), D X = X^2+2Y/K-1/K^2."""
import sympy as sp
K,X,p,Y=sp.symbols('K X p Y',real=True)
r=1/K
DK=2*K*(p-X); DX=X**2+2*Y*r-r**2
D=lambda f: sp.diff(f,K)*DK+sp.diff(f,X)*DX
z=K*X; F=r+K*X**2; a=F-2*r
w=X+sp.I*r; zeta=p+sp.I*Y
print('Dw = w^2 - 2i Im(w) zeta :',sp.simplify(D(w)-(w**2-2*sp.I*r*zeta))==0)
print('F = |w|^2/Im w           :',sp.simplify(F-(X**2+r**2)/r)==0)
print('DF/2 = a p + 2XY         :',sp.simplify(D(F)/2-(a*p+2*X*Y))==0)
print('Dz = 2zp+2Y-F            :',sp.simplify(D(z)-(2*z*p+2*Y-F))==0)
B=D(F)/(2*F); A=(D(z)+F)/2-z*B
u=(2*X-sp.I*a)/F
print('|u| = 1                  :',sp.simplify(sp.expand(u*sp.conjugate(u))-1)==0)
print('u = -i(z+i)/(z-i)        :',sp.simplify(u+sp.I*(z+sp.I)/(z-sp.I))==0)
print('zeta = u (A+iB)          :',sp.simplify(sp.expand(zeta-u*(A+sp.I*B)))==0)
print('G = A^2+B^2              :',sp.simplify(A**2+B**2-p**2-Y**2)==0)
Lam=D(z)**2-DK*D(F)
print('Lambda:=(Dz)^2-DK DF = 4G - 4F A + F^2 :',sp.simplify(Lam-(4*(p**2+Y**2)-4*F*A+F**2))==0)
print('constant state p=X, Y=-a/2: A = F/2, B = 0 :',sp.simplify(A.subs({p:X,Y:-a/2})-F/2)==0,sp.simplify(B.subs({p:X,Y:-a/2}))==0)
# one scalar test (V): 4G/F^2 = 1 + 2 D(z/F) + Lambda/F^2, Lambda >= 0, so mean(4G/F^2) >= 1 on a period
xi=z/F; eta=1/F
print('4G - F^2 = Lambda + 2F^2 D(z/F)       :',sp.simplify(4*(p**2+Y**2)-F**2-Lam-2*F**2*D(xi))==0)
print('Lambda/F^2 = (D xi)^2 + (D eta)^2     :',sp.simplify(Lam/F**2-D(xi)**2-D(eta)**2)==0)
print('4G/F^2 = (1 + D xi)^2 + (D eta)^2     :',sp.simplify(4*(p**2+Y**2)/F**2-(1+D(xi))**2-D(eta)**2)==0)
# general (h,b): |V|^2 = F^2-4bh and 4G = Lambda + |V|^2 - P with P = tr(adj(DM) A), A = L^T M + M L
h,b,s,k,Dk,Ds=sp.symbols('h b s k Dk Ds',real=True)
Kk=k**2
M=sp.Matrix([[1/Kk+Kk*s**2,Kk*s],[Kk*s,Kk]])
Lm=sp.Matrix([[0,-b],[h,0]])
A=Lm.T*M+M*Lm
Fg=b*M[0,0]+h*M[1,1]
print('general: -det(L^T M + M L) = F^2 - 4bh:',sp.simplify(-A.det()-(Fg**2-4*b*h))==0)
DM=M.diff(k)*Dk+M.diff(s)*Ds
Pm=DM[0,0]*A[1,1]+DM[1,1]*A[0,0]-2*DM[0,1]*A[0,1]
print('general: -det(DM+A) = -det(DM) + (F^2-4bh) - P :',sp.simplify(-(DM+A).det()+DM.det()-(Fg**2-4*b*h)+Pm)==0)
u_=M[0,0]-M[1,1]; v_=2*M[0,1]
Du=u_.diff(k)*Dk+u_.diff(s)*Ds; Dv=v_.diff(k)*Dk+v_.diff(s)*Ds
n=sp.Symbol('n',real=True)
print('definite h=b=n: P = n (u Dv - v Du), u=M11-M22, v=2 M12 :',sp.simplify(Pm.subs({h:n,b:n})-n*(u_*Dv-v_*Du))==0)
print('definite: u^2+v^2 = (F^2-4n^2)/n^2    :',sp.simplify(u_**2+v_**2-((Fg.subs({h:n,b:n}))**2-4*n**2)/n**2)==0)
