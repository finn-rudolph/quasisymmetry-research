"""Exact internal checks for the meridional determinant. No numerical sampling.

Run from repo root with
SW_MEM_GB=2 swarm/sw run X155 swarm/X155/check_rows.py
Uses a free first-order differential algebra. T, X on an unused coefficient
create new formal symbols. Only the listed product/derivative rules are used.
"""
from sympy import Matrix, Symbol, symbols, expand, diff, cancel, zeros, eye, Add

def check(value, name):
    for x in (value if isinstance(value, Matrix) else (value,)):
        if expand(x) != 0 and cancel(x) != 0:
            raise ArithmeticError(f"{name}: {cancel(x)}")

# The symbol n stands for D (no factor i here).
rho,c,q,t,k,z,A,Ap,n = symbols("rho c q t k z A Ap n")
g = -q-t
ell = -c
b = -1/(c*rho)
L = A/b
omega = L/rho**2
eta = L*omega
a0 = ell*k
T_tab = {n:0, c:q*c, A:0, Ap:0, rho:t*rho}
X_tab = {n:0, A:Ap, rho:-c*z*rho}

def deriv(x, tab, label):
    terms=[]
    for s in x.free_symbols:
        if s not in tab:
            tab[s]=Symbol(label+str(s))
        if tab[s]!=0:
            terms.append(diff(x,s)*tab[s])
    return expand(sum(terms))

def T(x): return deriv(x,T_tab,"T")
def X(x): return deriv(x,X_tab,"X")

m=X(omega)-a0*omega
y,d,u,e,s,w,h,r = vars8 = symbols("y d u e s w h r")
a=y-L*u
D=t*a+z*d+n*u

# Derive the basic rows directly from cylindrical strain
Tu=-n*a/rho**2-2*omega*D
Ta=k*d+eta*D
Pu=expand(Tu+omega*n*u)
Py=expand(Ta+omega*n*a+T(L)*u+L*Pu)
Xd=expand(-ell*(q*a+D+eta*D))
Xy=expand(-ell*(e+k*a-q*d+rho*h)+X(L)*u)
B=-rho**-2
delta=-ell*rho
f=c*(1+eta)
alpha=-eta*t
beta=k-eta*z
chi=(eta*t-g)/b
H=chi/c
J=beta*f/c
p=2*eta*t
Ip=B*delta
M=-2*(k+z)*omega
check(Py-alpha*y-beta*d-A*chi*u,"Py")
check(Pu-B*n*y+2*omega*(t*a+z*d),"Pu")
check(Xy-c*e-delta*h+ell*k*a-ell*q*d-X(L)*u,"Xy")
check(Xd-f*n*u+ell*((q+t+eta*t)*a+(1+eta)*z*d),"Xd")
check(Ip-1/(b*rho**2),"Ip")
print("basic cylindrical rows: OK",flush=True)

# P acts on coefficients as T. sigma=s=Xu-c B D d.
s0=s+c*B*n*d
Ptab=dict(T_tab)
Xtab=dict(X_tab)
def PP(x): return deriv(x,Ptab,"T")
def XX(x): return deriv(x,Xtab,"X")
Ptab.update({y:Py,d:e,u:Pu,h:0})
Xtab.update({y:Xy,d:Xd,u:s0,h:r/A,s:(w-r/A)/A})
Xe=expand(PP(Xd)+a0*e+m*n*d)
Xtab[e]=Xe
Pe=expand((XX(Py)-PP(Xy-c*e)-T(c)*e-a0*Py-m*n*y)/c)
Ptab[e]=Pe
Ps=expand(XX(Pu)-a0*Pu-m*n*u-PP(c*B*n*d))
Ptab[s]=Ps
Pw=expand(-m*n*h+A*(XX(Ps)-a0*Ps-m*n*s))
Ptab[w]=Pw
Pr=-A*m*n*h
Ptab[r]=Pr
C=expand(XX(Pe)-PP(Xe)-a0*Pe-m*n*e)
for row in [Pe,Xe,Ps,Pw,Pr,C]:
    for term in Add.make_args(row):
        assert term.as_powers_dict()[A]>=0, ("negative power of A", term)
        assert sum(term.as_powers_dict()[v] for v in vars8)==1, ("nonlinear",term)
print("three commutators, propagation of w and last constraint: regular in A, linear in state",flush=True)
ch=expand(Pe-J*n*u-M*n*y-H*(h+A*s0)-alpha*e)
check(diff(ch,n)+diff(ch,s)+diff(ch,e)+diff(ch,h),"Pe principal")
for v in (e,h,s,w,r,n): check(diff(ch,v),f"Pe {v}")
for v in (e,h,d,u,y,s):
    # At A=0 the part of T(Xu) surviving when y,d,e vanish.
    if v in (h,u,s):
        expect={h:Ip*n,u:-2*Ap*Ip*n,s:0}[v]
        check(diff(Ps+PP(c*B*n*d),v).subs(A,0)-expect,f"low s0 {v}")
check(diff(Pe,u).subs(A,0)-k*n,"low Pe u")
check(diff(Pe,h).subs(A,0)-rho*g,"low Pe h")
print("Pe and the joining low-mode limit: OK",flush=True)

# Read coefficients after D=lambda^2 and column scaling by lambda^weights
weights=(0,1,1,2,3,5,1,3)
M1=zeros(8); M0=zeros(8)
C5=zeros(1,8); C4=zeros(1,8)
for i,expr in enumerate([Ptab[v] for v in vars8]+[C]):
    wmax=1+weights[i] if i<8 else 5
    for j,v in enumerate(vars8):
        aij=expand(diff(expr,v))
        for term in Add.make_args(aij):
            if not term: continue
            dn=term.as_powers_dict()[n]
            order=2*dn+weights[j]
            assert order<=wmax,(i,j,order,wmax,term)
            if order>=wmax-1:
                aij0=term.subs(n,1)
                if i==8: (C5 if order==wmax else C4)[0,j]+=aij0
                else: (M1 if order==wmax else M0)[i,j]+=aij0
xvec=Matrix(vars8)
check(M1*xvec-Matrix([beta*d+A*chi*u,e,B*y,J*u+A*chi*B*d+A*H*s,0,0,0,0]),"M1")
S=q-t
Cd=c*B*(p-2*S)
Vu=B*(X(L)+a0*L)-2*omega*z*f-m
slow0=Matrix([Cd*d+Vu*u+p*s+Ip*h,
              A*Vu*c*B*d+A*Cd*f*u+A*(Vu-m)*s+p*w+Ip*r,0,-A*m*h])
check(M0[4:,:]*xvec-slow0,"M0 slow")
check((C5*xvec)[0]-J*s-H*w,"C5")
CY=-T(f*B)-(T(f)+f*p)*B
CE=-4*m-Vu
check((C4*xvec)[0]-CY*y-CE*e,"C4")
check(C5*M1,"C5 M1")
print("scaled matrix M1, M0 slow rows, C5, C4: OK",flush=True)

fast=M1[:4,:4]
Lrow=(C5*M0+C4*M1)[:,:4]
St=S+eta*q/(1+eta)
check((Lrow*xvec[:4,:])[0]+4*(f*B*St*(beta*d+A*chi*u)+m*(A*chi*B*d+J*u)),"fast row")
det=beta*J-A**2*chi**2*B
check(fast.det()+B*det,"fast determinant")
check((fast**2).extract([1,2],[1,2])-Matrix([[A*chi*B,J],[beta*B,A*chi*B]]),"fast square")
print("fast row, determinant and square: OK",flush=True)
dstar=A**2*chi*H
ustar=-A*beta*H
check(fast*Matrix([0,dstar,ustar,0])+det*M1[:4,4],"slow lift")
astar=p*det+Cd*dstar+Vu*ustar
bstar=A*(Cd*f*ustar+Vu*c*B*dstar+(Vu-m)*det)
check((astar-p*det)*J+H*(bstar+A*m*det),"slow cancellation")
print("slow lift and projective cancellation: OK",flush=True)
print("all exact checks passed")
