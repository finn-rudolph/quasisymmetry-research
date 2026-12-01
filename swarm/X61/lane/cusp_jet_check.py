"""Direct Taylor substitution for the second moment at an ordinary Case B stop.
The recurrence also gives the rank of the next two moment conditions.
E=1 and m(0)=0.
"""
from pathlib import Path
import sympy as sp

def first():
    h,P=sp.symbols('h Phi',real=True,nonzero=True)
    d,g=sp.symbols('d g',real=True)
    f=sp.factor
    c=P/4+g/32
    X=[-h*h/(1+h*h)];Y=[-h/(1+h*h)]
    w=[sp.Integer(4)];u=[1/w[0]];m=[sp.Integer(0)]
    Sdiv=[Y[0]];A=[Y[0]];R=[h*h/(1+h*h)];b=[1/h];force=[P/4]
    def prod(a,b,n):
        return sum(a[j]*b[n-j] for j in range(n+1) if j<len(a) and n-j<len(b))
    for n in range(1,5):
        w.append(f(2*prod(X,w,n-2)/n));m.append(f(2*prod(Y,u,n-2)/n))
        u.append(f(-prod(w,u,n)/4));A.append(f(prod(w,force,n-1)/n));Sdiv.append(f(A[n]/(n+1)))
        force.append(f(-d*m[n]-g*(prod(m,m,n)+prod(u,u,n))/2))
        R.append(f(prod(X,X,n)+prod(Y,Y,n)))
        b.append(f((Sdiv[n]-prod(w,Y,n)/2-prod(R,b,n))/R[0]))
        rx=f(-prod(b,Y,n)+2*prod(Y,Y,n-2)-w[n]/4)
        ry=f(prod(b,X,n)-2*prod(X,Y,n-2))
        det=n*n-1+1/h**2
        X.append(f((rx*(n+1+2*X[0])-(1/h-2*Y[0])*ry)/det))
        Y.append(f(((n+1+2*Y[0]/h)*ry+(1/h+2*X[0]/h)*rx)/det))
        R[n]=f(R[n]+2*(X[0]*X[n]+Y[0]*Y[n]))
        b[n]=f(b[n]+2*X[n]/h-2*Y[n])
    H=[f(2*(n==0)-prod(b,Sdiv,n)) for n in range(5)]
    T=[f(prod(u,H,n)-prod(m,A,n)) for n in range(5)]
    K=[f(prod(u,[T[1],2*T[2],3*T[3],4*T[4]],n)-2*c*m[n]+d*(prod(m,m,n)+prod(u,u,n))/2)
       for n in range(4)]
    assert f(K[0]-(4*P*h+d)/32)==0
    assert f(K[1]-(6*h**4-P**2*(1+h*h)**2*(1+4*h*h))/(8*(1+h*h)*(1+3*h*h)))==0
    # At the stop p=0, the coefficient of p'''' vanishes. These are all
    # the nonzero jets that occur in the statement's original polynomial.
    stream=Path('degenerate_axis.md').read_text().split('Phat = ')[1].split('```')[0].strip()
    table=dict(u=sp.Rational(1,4),m=0,aF=0,aG=0,dFG=d,dGG=g,eta=0,aFF=0,aFFF=0,I=sp.I)
    for j in range(5):
        p=sp.factorial(j)*(X[j-1]+sp.I*Y[j-1]) if 1<=j<=3 else sp.Integer(0)
        table['p'+str(j)]=p;table['q'+str(j)]=sp.conjugate(p)
    assert f(eval(stream,{'__builtins__':{}},table)-8*K[1])==0
    print('K(0) =',K[0])
    print("K'(0) =",K[1])
    print("The original complex polynomial equals 8 K'(0) at the cusp.")
    jac=sp.Matrix(K[2:4]).jacobian([d,g]).applyfunc(f)
    print("Jacobian of K2,K3 in the forcing parameters is",jac)
    assert not any(q.has(d,g) for q in jac)
    det=f(jac.det())
    assert f(det-P*h*h*(240*h**4+57*h*h+5)/(1536*(8*h*h+1)*(15*h*h+1)))==0
    print("Jacobian determinant =",det)
    return (h,P,d,g),K
if __name__=='__main__':first()
