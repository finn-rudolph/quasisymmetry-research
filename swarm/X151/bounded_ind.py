"""Bounded-pole indicial roots needed in level5.md, directly from Q,C,M,N."""
from sympy import symbols, I as J, Rational as rat, factor, Matrix
from zero_norm import coeff
from pole7 import build
from jet import group

def check(src=None):
    if src is None:src=build()
    a,F=src
    r,n,d,W,Z,U,V,H,E,B,R=symbols("r n d W Z U V H E b20 R")
    b11=symbols("b11")
    env=dict(k=1,ki=1,nu=n,ni=1/n,b02=B+E,b11=b11,j2=n*H,pp=2-2*B+2*E-d,I2=W/n,x=J*n,P0=J*n*(1+r),T0=Z/n)
    env.update({f'{k}{j}':0 for k in 'PT' for j in range(1,10)})
    def face(p):
        h=group(a,p,k=1,ki=-1)
        assert max(h)==(4 if p==F['N'] else 2)
        return h[max(h)]
    faces={tag:face(F[tag]) for tag in ('Q','C','M','N')}
    e=r+rat(1,2)+J*b11
    q=coeff(a,faces['Q'],env)
    print("Q0",q,flush=True)
    assert factor(q.subs(E,e))==0
    print("E pivot",factor(q.diff(E)),flush=True)
    assert factor(q.diff(E)/n**2)==-2
    env['b02']=B+e
    env['pp']=2-2*B+2*e-d
    L=coeff(a,faces['N'],env)+2*J*n*coeff(a,faces['M'],env)/5
    print("N0+2JnM0/5",factor(L),flush=True)
    assert factor(L+4*J*n**3*(r+1)**2*(2*r+1)/15)==0
    for name,f in faces.items():
        if name in ('M','N'):continue
        assert all(deg<=0 or k in env or not k.startswith(('T','P')) for k,deg in zip(a.names,f.degrees()))
    y=[]
    for k in ('Q','C'):
        f=faces[k]
        row=[]
        for j,scale in [('P',J*n),('T',1/n)]:
            h=sum(coeff(a,f.derivative(a.idx[j+str(i)]),env)*(-2*J*n*r*R)**i for i in range(10))
            row.append(factor(scale*h))
        print(k,'V,U',row,flush=True)
        y.append(row)
    det=factor(Matrix(y).det()*(-2)*(1+r*R))
    print('determinant',det,flush=True)
    assert factor(det+2*n**3*(1+r*R)*(3+2*r*R)*(2*R**2*r**2+2*R*r**2+R*r-4*r**2-6*r-2)/3)==0
    for rho in [-1,-rat(1,2)]:
        print('r',rho,factor(det.subs(r,rho)),flush=True)
    print("BOUNDED_INDICIAL_PASS",flush=True)
if __name__=='__main__':check()
