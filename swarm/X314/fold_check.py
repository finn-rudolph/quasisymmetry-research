"""Taylor checks in point-fold.md, including the variable normal derivative extension."""
import sympy as sp
import sys
import traceback

N = 6
c,b,x,z,p,d = sp.symbols("c b x z p d")
F = sp.symbols("f0:"+str(N+2))
def simp(a): return sp.expand(a)
def add(a,e):return [simp(k+h) for k,h in zip(a,e)]
def mul(a,e):return [simp(sum(a[j]*e[i-j] for j in range(i+1))) for i in range(len(a))]
def times(a,s):return [simp(u*s) for u in a]
def diff(a):return [(i+1)*v for i,v in enumerate(a[1:])]+[0]
def pwr(a,i):
    res=[sp.Integer(1)]+[0]*(len(a)-1)
    for j in range(i):res=mul(res,a)
    return res

def build():
    # z=sin(theta)*Z
    X=[0,c]+[0]*N
    Z=[0,sp.Integer(1)]+[0]*N
    phi=0
    f=1+b*b
    for i in range(1,N+1):
        a,bv=X[:i+1],Z[:i+1]
        A=[pwr(a,j) for j in range(i+1)]
        B=[pwr(bv,j) for j in range(i+1)]
        def val(q,h,k):
            # if h=1 divide by sin(theta)
            res=0
            for (r,t),coef in sp.Poly(q,x,z).terms():
                if not coef or r+t>i:continue
                if t%2!=h:raise ValueError("asymmetric")
                res += coef*(1-c*c)**(t//2)*sum(A[r][j]*B[t][k-j] for j in range(k+1))
            return simp(res)
        v=sp.Poly(simp((F[i]/2 if i%2==0 else 0)-val(phi,0,i)),c)
        for (r,),coef in v.terms():
            if not coef:continue
            if (i-r)%2 or r>i:raise ValueError(f"bad term {v}")
            phi+=coef*x**r*(x*x+z*z)**((i-r)//2)
        phi=simp(phi)
        if val(phi,0,i)!=(F[i]/2 if i%2==0 else 0):raise ValueError("wrong strength")
        qx=phi.diff(x)+b*b*sum((-x)**j*sp.binomial(j+2,2) for j in range(i))
        X[i+1]=val(qx,0,i-1)/(i*(i+1))
        Z[i+1]=val(phi.diff(z),1,i-1)/(i*(i+1))
    R=X[:]
    R[0]=1
    D=lambda a:[sp.diff(u,c) for u in a]
    # q_theta=(-sin(theta) X_c, c Z-(1-c^2)Z_c)
    Y=add(times(Z,c),times(D(Z),c*c-1))
    U=mul(R,add(mul(diff(X),Y),times(mul(diff(Z),D(X)),1-c*c)))
    inv=[sp.Integer(1)]+[0]*(N+1)
    for j in range(1,N+2):
        inv[j]=simp(-sum(R[m]*inv[j-m] for m in range(1,j+1)))
    inv2=mul(inv,inv)
    ps=[sp.Integer(0)]+[-b*sp.diff(inv2[i],c)/(i+1) for i in range(N+1)]
    # psi_theta=sin(theta)*ps
    C=mul(mul(R,R),ps)
    G=add(mul(Y,Y),times(add(mul(D(X),D(X)),mul(C,ps)),1-c*c))
    fval=[f]+[(F[i] if i%2==0 else 0) for i in range(1,N+2)]
    pval=times(fval,d)
    pval[0]=p
    A=mul(fval,mul(R,R))
    A[0]-=b*b
    # U'-A-p C sin = theta'(p G+F C sin)
    lhs0=add(diff(U),times(A,-1))
    lhs1=times(mul(pval,C),-1)
    rhs0=mul(pval,G)
    rhs1=mul(fval,C)
    s=sp.symbols('s')
    # U up to t^(N+1) needs diff(X),diff(Z) only to t^N, since Y(0)=X_c(0)=0.
    L=[simp(lhs0[i]+s*lhs1[i]) for i in range(N+1)]
    H=[simp(rhs0[i]+s*rhs1[i]) for i in range(N+1)]
    def test(name, got, expected):
        if simp(got-expected)!=0:
            raise ValueError(f"{name}: discrepancy {got-expected}")
        print(name, "=", sp.factor(got))
    for i in (0,1):
        test(f"L{i}", L[i], 0)
        test(f"H{i}", H[i], 0)
    test("L2", L[2], F[2]-f*(c*c+b*b)-b*p*s)
    test("H2", H[2], p+b*f*s)
    test("L3", L[3], -c*F[2]*(4*b*b-3)/3)
    test("H3", H[3], 0)
    test("12L4",12*L[4], (10*b**4+6*b**2-16)*c*c*F[2]
         +(5*b**4-7*b**2)*F[2]-b*F[2]*(12*d+p)*s-4*F[2]**2+24*F[4])
    test("12H4",12*H[4],F[2]*(b**3*s+13*b*s+12*d+4*p))
    delta=sp.Poly(simp(L[4]*H[2]-H[4]*L[2]),c)
    poly=0
    for (r,),coef in delta.terms():
        if coef and r%2:raise ValueError("parity")
        poly+=coef*(1-s*s)**(r//2)
    test("cubic coefficient",sp.Poly(poly,s).nth(3),-b*F[2]*f**2*(10*b*b-3)/12)
    # Allow all three coefficients of FC, FG, G to change independently
    # on the initial circle. Remove the single factor of c at degree five
    # and the single factor of b from the FC column.
    def normalized_entry(val,i,col):
        ans=0
        for (u,r),coef in sp.Poly(simp(val),b,c).terms():
            if not coef:continue
            if u%2!=int(col==1) or r%2!=i%2:raise ValueError("matrix parity")
            ans+=coef*sp.Rational(3,4)**(u//2)*(1-s*s)**(r//2)
        return simp(ans)
    cols=[lhs0,times(rhs1,s),mul(fval,G),G]
    matrix=sp.Matrix([[normalized_entry(vals[i],i,col) for col,vals in enumerate(cols)]
                      for i in [2,4,5,6]])
    det=sp.Poly(matrix.det(method='domain-ge'),s)
    test("variable-coefficient determinant, fifth power",det.nth(5),
         sp.Rational(4537890,22118400)*F[2]**3)
    print("All identities passed over Q.")
if __name__=="__main__":
    try:build()
    except Exception:
        traceback.print_exc()
        print("stopped with no answer")
        sys.exit(3)
