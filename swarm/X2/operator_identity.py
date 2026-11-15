"""Independent exact verification of the Cartesian Raychaudhuri identity.

No assumptions are imposed on the arbitrary B or symmetric h in this check.
The trace Hessian term is retained; allowed trace-free variations then give (5.4).
"""
import sympy as s
x=s.symbols('x y z')
B=s.Matrix([s.Function('B'+str(i))(*x) for i in range(3)])
h=s.zeros(3)
for i in range(3):
    for j in range(i,3):h[i,j]=h[j,i]=s.Function('h'+str(i)+str(j))(*x)
M=B.jacobian(x);a=M*B
sigma=h*B
transport=sigma.jacobian(x)*B+M.T*sigma
w=(B.T*h*B)[0]
divh=s.Matrix([sum(s.diff(h[i,j],x[i]) for i in range(3)) for j in range(3)])
lap=lambda f:sum(s.diff(f,xx,2) for xx in x)
trace=s.trace(h)
Ric=s.Matrix(3,3,lambda i,j:(s.diff(divh[j],x[i])+s.diff(divh[i],x[j])-lap(h[i,j])-s.diff(trace,x[i],x[j]))/2)
inner=lambda H,K:sum(H[i,j]*K[i,j] for i in range(3) for j in range(3))
Dh=sum((B[k]*h.diff(x[k]) for k in range(3)),s.zeros(3))
cross=sum(B[j]*M[k,i]*(s.diff(h[i,j],x[k])-s.diff(h[k,j],x[i])) for i in range(3) for j in range(3) for k in range(3))
lhs=sum(s.diff(transport[i],x[i]) for i in range(3))-lap(w)/2
rhs=(B.T*Ric*B)[0]+(B.T*s.hessian(trace,x)*B)[0]/2+a.dot(divh)+inner(Dh,M)+cross+inner(h,a.jacobian(x))
result=s.expand(lhs-rhs)
assert result==0
print('div(L_B sigma)-Delta(h(B,B))/2 identity: literal zero; arbitrary B,h',flush=True)
