"""Large-angle checks in lsurface.md. Q, Q(i), and polynomial algebra."""
from lproject import *
from lisojets import Chart
from diagonal import Diag
from flint import fmpq

def faces(r):
    p=polys(r)
    rows=[]
    for f,a,c in zip(p,[4,5,5,5],[1,-1,0,1]):
        for mon,val in f.to_dict().items():
            k=lambda n:int(mon[r.idx[n]])
            h=a-k('p0')-k('t0')-k('H')-2*k('A')-k('m')
            g=c+k('K')-k('r')+k('G')-k('iG')+k('A')
            assert h>=0
            if not h:assert g==0,(r.ctx.from_dict({mon:val}),g)
            assert k('t0')<=1
            if h<2*g:rows.append((len(rows),c,r.ctx.from_dict({mon:val})))
    assert len(rows)==1 and rows[0][1]==0
    same(convert(r,rows[0][2]),-288*w*v**2*m**4/e)
    # Omitting D, as it has the exceptional term, take the leading normal forms
    # and two derivatives. The monomial factors are checked for the full list
    # in lproject.py. This uses U,b,Z as in the text.
    eq=[]
    for f in (p[0],p[1],p[3]):
        tab=r.group(f,m=1,H=1,A=2,p0=1,t0=1)
        v0=convert(r,tab[max(tab)],G=1,iG=1,K=L,r=1/L,e=1,ie=1,p0=1,t0=I,m=4*z/L,H=I*u,A=I*b)
        num,den=s.fraction(s.cancel(v0))
        assert len(s.Poly(den,L).terms())==1
        eq.append(num)
    V={L:L*(2+2*z+L/2),u:b+(3*z+2-u)*u+L*z/2,b:6*z*(z-u)-b*(2*u-4-4*z-L/2),z:z*(4+3*z+L/2-u)}
    D=lambda f:s.expand(sum(f.diff(x0)*q for x0,q in V.items()))
    eq+=[D(f) for f in eq]
    eq+=[D(f) for f in eq[-3:]]
    q=s.Symbol('q')
    gb(eq+[z*q-1],[u,b,z,L,q],[s.Integer(1)])
    gb([h.subs(z,0) for h in eq]+[L*q-1],[u,b,L,q],[2*u**2+u*L-2*b,4*u*b+b*L])
    print('support and leading ideals checked')

def pull(r,ff,**kv):
    f=r.coeff(ff,**kv)
    return convert(r,f,L=L,il=1/L,G=G,g=1/G,i=I,j=1/(5*L-2) if r.root==0 else 1/(L-12))
def part(r,ff,k,**kw):
    return pull(r,ff,G=max(0,k),g=max(0,-k),**kw)
def root2(src):
    r=Chart(src,2)
    M=r.M
    # First-order pair multiplied by det. The coefficient of q is obtained
    # from the G^1 term at order h^2, since first-order corrections to
    # U,b have no positive G powers.
    _,u1,b1,F=next(r.apply(1))
    assert not any(k.degrees()[r.idx['G']]>0 for k in [u1,b1]+F)
    a=r.coeff(r.eq[0][2],u=0,b=0,G=1)
    bb=r.coeff(r.eq[1][2],u=0,b=0,G=1)
    c=r.red(bb*M[0][1]-a*M[1][1])
    d=r.red(a*M[1][0]-bb*M[0][0])
    Q=[r.red(r.det*r.coeff(f[2],u=0,b=0,G=1)+c*j0+d*j1) for f,(j0,j1) in zip(r.eq,M)]
    assert not Q[0] and not Q[1]
    p=s.Matrix([pull(r,f) for f in F]);q=s.Matrix([pull(r,f) for f in Q[2:]])
    assert not s.cancel(s.Matrix.hstack(p,p.diff(m)).det())
    assert p.diff(m)[1]!=0 and q[1]!=0
    assert all(v0.free_symbols<={L} for v0 in [s.cancel(p.diff(m)[1]/e),q[1]])
    assert all(not v0.diff(m,2) for v0 in p)
    assert s.cancel(s.Matrix.hstack(q,p.diff(m)).det()/e).free_symbols<={L}
    print('third root q and mh column determinant',s.factor(s.Matrix.hstack(q,p.diff(m)).det()))
    assert s.cancel(s.Matrix.hstack(q,p.diff(m)).det())!=0
def root1(src):
    r=Chart(src,1)
    states=list(r.apply(3))
    assert not any(states[0][3])
    f2=states[1][3];f3=states[2][3]
    I0,P=s.symbols('I P')
    A=e*m*m
    B=I*(2*I0-P)*m
    U0=-L**2*e*(2*A*(L**3+13*L**2+66*L+72)+B*(L**3+13*L**2+68*L+144)-6*L-72)/(L-12)
    V0=L*e*(2*A*(L**2+8*L+8)+B*(L+4)**2-8)/6
    U1=3*L*e*(L**4+17*L**3+124*L**2+368*L-576)/(4*(L-12))
    V1=-e*(L**3+12*L**2+48*L-64)/8
    for j,(p0,p1) in enumerate([(U0,U1),(V0,V1)]):
        assert f2[j].degrees()[r.idx['G']]<=0 and f3[j].degrees()[r.idx['G']]<=1
        same(part(r,f2[j],0),p0)
        same(part(r,f3[j],1),p1*m)
    det=s.cancel((U0*V1-V0*U1).subs(m,0)/e**2)
    assert det!=0 and det.free_symbols<={L}
    print('second root leading coefficients checked')
def root0(src):
    r=Chart(src)
    states=list(r.apply(4))
    assert not any(states[0][3]) and not any(states[1][3])
    ff=states[2][3][1];gg=states[3][3][1]
    assert ff.degrees()[r.idx['G']]<=1 and gg.degrees()[r.idx['G']]<=1
    I0,P,A3,H22=s.symbols('I P a H22')
    alpha=197-88*H22/e+392*I0-182*P
    beta=96*H22/e-48*P+24*A3-11
    Q=-16*e*(8*L+41)/(3*(5*L-2))
    A=-I*(alpha*L+328)/(8*L*(8*L+41))
    B=(beta*L**2+24*L+128)/(8*L*(8*L+41))
    same(part(r,ff,1),Q*m)
    same(part(r,ff,0,m=3),Q*204*e**2/(8*L+41))
    same(part(r,ff,0,m=0),-A*Q)
    same(part(r,gg,1,m=0),-B*Q)
    same(pull(r,ff).subs(m,-I/(L*G)),-2*I*e*(alpha-64)/(3*(5*L-2)))
    D=lambda f:s.cancel(f.diff(L)*L*(2+L/2))
    same(D(A)+L*A/2-2*I/L,-9*I*L*(alpha-64)/(16*(8*L+41)**2))
    same(D(B)+2*B-1,((73*beta-1216)*L**2+(328*beta-12544)*L-32304)/(16*(8*L+41)**2))
    print('first root coefficients and derivatives checked')
def diagonal(src):
    r=Diag(src)
    L0,i,e0,I0,P,a,C,Y,r0=r.get('L i e I P a C Y m')
    ans=[]
    for n,uu,bb,F in r.apply(4):
        v0=r.red(F[0]-9*L0*F[1]/2)
        ans.append(r.sub(v0,H22=e0*(2*P-a)/4))
    assert not any(ans[:3])
    aa=-(673*r0/3+133+392*I0-226*P)/22
    co=[fmpq(-35888671875,19078),fmpq(6944162400,9539),fmpq(-346032180025,1545318)]
    acc=r.zero
    for v0,cf in enumerate(co,1):
        y=fmpq(v0)
        a0=r.sub(ans[-1],L=y,il=1/y,j=1/(5*y-2),C=i*y*r0/(y+4)**2,Y=i*((10*y+34)*r0/(3*(y+4)**2)-1/y),a=aa)
        acc+=cf*a0
    print('diagonal combination',acc)
    assert acc==e0*r0**6
if __name__=='__main__':
    r=Reduced()
    root2(r);root1(r);root0(r)
    diagonal(r)
    faces(r)
    print('L HIGH PASS')
