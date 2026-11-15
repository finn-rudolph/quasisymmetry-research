"""Exact check in a provably flat coordinate metric of vacuum family V1."""
import sympy as s
x,h,z=s.symbols('chi H z',real=True);q=(x,h,z)
W=s.exp(2*s.exp(-x)*s.cos(h));g=s.diag(1/W,1/W,1)
B=s.Matrix([W,0,1]);u=s.Matrix([-s.tan(h),1,1+s.tan(h)])
def grad(f):return s.Matrix([s.diff(f,v) for v in q])
def div(v):return W*sum(s.diff(v[i]/W,q[i]) for i in range(3))
L=s.zeros(3)
for i in range(3):
    for j in range(3):
        L[i,j]=sum(u[k]*s.diff(g[i,j],q[k])+g[k,j]*s.diff(u[k],q[i])+g[i,k]*s.diff(u[k],q[j]) for k in range(3))
checks={'flat':s.diff(s.log(W),x,2)+s.diff(s.log(W),h,2),
        'divB':div(B),'divu':div(u),'bracket':B.jacobian(q)*u-u.jacobian(q)*B,
        'dot':(u.T*g*B)[0]-1,'strong':L*B,'closed_Bflat':g*B-s.Matrix([1,0,1]),
        'G':B.dot(grad(W+1))+W**2*s.log(W)}
for name,value in checks.items():
    out=value.applyfunc(s.simplify) if isinstance(value,s.MatrixBase) else s.simplify(value)
    ok=out==s.zeros(*out.shape) if isinstance(out,s.MatrixBase) else out==0
    print(name,ok,flush=True);assert ok
assert s.simplify(L[0,1]+1/(s.cos(h)**2*W))==0
print('V1 exact vacuum/strong-QS identities passed; witness strain nonzero.',flush=True)
