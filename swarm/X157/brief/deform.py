"""Nonzero azimuthal strain harmonics at the two rotational controls.
Run SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/brief/deform.py
"""
import sympy as sp
x,z,l,t=sp.symbols('x z l t')
R=1+x
one=sp.Integer(1)
psi_v=(t-1)**4+(t/2-24*t*(t-1)**2)*z**2+(48*t**2-32*t)*z**4-64*t*z**6/5
psi_r=(t-1)**2/8+3*one/2*((t**2/2+t)*sp.log(t)-5*t**2/4+t+one/4)-3*(t*sp.log(t)-t+1)*z**2+z**4
def homogeneous(expr,m):
    return sum(t0*x**i*z**j for (i,j),t0 in sp.Poly(expr,x,z).terms() if i+j==m)
def coeffs(expr,m):
    p=sp.Poly(expr,x,z)
    return [p.nth(m-j,j) for j in range(m+1)]
def run(psi,order):
    assert sp.simplify(4*t*psi.diff(t,2)+psi.diff(z,2)-t)==0
    Psi=sp.series(psi.subs(t,R**2),x,0,order+2).removeO()
    Psi=sum(homogeneous(Psi,j) for j in range(2,order+2))
    print('Psi through degree',order+1, Psi)
    vx=R*Psi.diff(z); vz=-R*Psi.diff(x)
    d,c=sp.symbols('D C')
    A=0; B=0; D=d
    columns=[d,c]
    rows=[]
    for m in range(order+1):
        E1=l*A+R**2*D.diff(x)
        E2=l*B+R**2*D.diff(z)
        A-=homogeneous(vx*E1+vz*E2+2*R*A+2*l*R**2*D,m)/2
        if m==0:
            B=c
        else:
            cm=sp.Symbol('C'+str(m));columns.append(cm)
            B+=cm*x**m-sp.integrate(homogeneous(R*(A.diff(x)+B.diff(z)+l*D)+A,m-1),z)
        mixed=A.diff(z)+B.diff(x)
        Sx=homogeneous(l*A+R**2*D.diff(x)+2*vx*A.diff(x)+vz*mixed,m)
        Sz=homogeneous(l*B+R**2*D.diff(z)+vx*mixed+2*vz*B.diff(z),m)
        D-=(x*Sx+z*Sz)/(m+1)
        if m:
            rows+=coeffs(Sz.diff(x)-Sx.diff(z),m-1)
            M=sp.Matrix(rows).jacobian(columns)
            print('degree',m,'shape',M.shape)
            if m<=3:
                print('rows',M[-m:,:].applyfunc(sp.factor))
            if M.rows>=M.cols:
                import itertools
                gcd=0
                for idx in itertools.combinations(range(M.rows),M.cols):
                    minor=M[list(idx),:].det(method='domain-ge')
                    gcd=sp.gcd(gcd,minor)
                print('gcd',sp.factor(gcd))
    assert sp.cancel(gcd/(l**2+1)**2/l**(4 if psi==psi_r else 3)) in (1,8)
    for val in (sp.I,-sp.I):
        MM=M.subs(l,val)
        assert MM.rank()==3
        assert MM*sp.Matrix([1,0,0,0,0])==sp.zeros(6,1)
        assert MM*sp.Matrix([0,1,1,0,0])==sp.zeros(6,1)
    print("At l = +/- i rank 3 with precisely the translation and tilt kernel.")
for psi in (psi_r,psi_v):
    run(psi,3)
