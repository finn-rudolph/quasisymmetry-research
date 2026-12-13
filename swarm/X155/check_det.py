"""Second exact internal test, starting from a diagonal flux-coordinate metric.

SW_MEM_GB=2 swarm/sw run X155 swarm/X155/check_det.py

No check_rows imports or scaled row construction used for the full determinant.
All samples are local force-balanced rotational jets. They test the algebra,
including cancellation in the determinant. They are not evidence for coverage.
"""
from flint import ctx, fmpq as Q, fmpq_series as Series, fmpq_poly as Polynomial, fmpq_mat
import argparse
import hashlib

# Linear expressions in 8 data at a point, scalar-polynomial in angular
# derivative D, Taylor in flux x and local meridian parameter t.  Products
# are only used when at least one factor is scalar. Cap XCAP is inclusive.
extra=0
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--extra",type=int,default=0)
    extra=parser.parse_args().extra
    assert extra>=0
XCAP=8+extra
ctx.cap=21+2*extra

class J:
    def __init__(self, a):
        if isinstance(a,dict):
            self.v=a
        elif isinstance(a, J):
            self.v=a.v
        else:
            self.v={(0,0,0): Series(a)}
    def __add__(self,b):
        b=J(b)
        v=dict(self.v)
        for k,a in b.v.items():
            v[k]=v.get(k,0)+a
        return J(v)
    __radd__=__add__
    def __neg__(self): return J({k:-a for k,a in self.v.items()})
    def __sub__(self,b): return self+(-b)
    def __rsub__(self,b): return -self+b
    def __mul__(self,b):
        v={}
        for (i,p,j),u in self.v.items():
            for (k,q,l),w in J(b).v.items():
                if i+k>XCAP: continue
                assert not (j and l)
                z=(i+k,p+q,j+l)
                v[z]=v.get(z,0)+u*w
        return J(v)
    __rmul__=__mul__
    def scalar(self,i):
        return self.v.get((i,0,0),Series(0))
    def inv(self):
        assert all(not p and not j for i,p,j in self.v)
        a=[1/self.scalar(0)]
        for i in range(1,XCAP+1):
            a.append(-a[0]*sum(a[i-k]*self.scalar(k) for k in range(1,i+1)))
        return J({(i,0,0):u for i,u in enumerate(a)})
    def __truediv__(self,b): return self*J(b).inv()
    def __rtruediv__(self,b): return b*self.inv()
    def __pow__(self,n):
        assert n>=0
        z=J(1)
        for _ in range(n): z=z*self
        return z
    def dx(self):
        return J({(i-1,p,j):i*a for (i,p,j),a in self.v.items() if i})
    def dt(self):
        return J({k:a.derivative() for k,a in self.v.items()})
    def coeff(self,jj):
        return J({(i,p,0):a for (i,p,j),a in self.v.items() if j==jj})
    def replace(self,table):
        # Multiply the row by the matrix mapping variables to their derivatives.
        return sum((self.coeff(j)*col for j,col in enumerate(table,1)),J(0))
    def at0(self):
        return self.scalar(0)[0]
    def entry(self,j,radial=0):
        terms={p:u for (i,p,l),u in self.v.items() if i==radial and l==j}
        assert min((u.prec for u in terms.values()),default=1)>0
        return Polynomial([terms[p][0] if p in terms else 0
                           for p in range(1+max(terms,default=0))])
    def vanishes(self,max_x=0,nt=8):
        for (i,p,j),a in self.v.items():
            if i>max_x: continue
            assert a.prec>=nt
            if any(a[k] for k in range(nt)): return False
        return True

def axis(i=0,p=0,j=0):
    return J({(i,p,j):Series(1)})
x=axis(i=1)
D=axis(p=1)
y,d,u,e,s,w,h,r=[axis(j=j) for j in range(1,9)]

def geometry(kind,pairing,slope,curv,pp):
    """Orthogonal plane map with (rho,Z)_t=a(C,S), (rho,Z)_x=l(-S,C).
    Force balance closes b_x. Start on a circle of radius 2, major radius 4.
    At t=0 the radial direction of that circle is (3/5,-4/5)."""
    t=Series([0,1])
    co=(3*t.cos()-4*t.sin())/5
    si=(4*t.cos()+3*t.sin())/5
    A=pairing+slope*x+curv*x*x
    rho=J(4+2*co)
    a=J(2)
    C=J(-si)
    S=J(-co)
    if kind=="ordinary":
        b=J(2+si)
    elif kind=="shear":
        b=17/(rho*rho)
    elif kind=="ratio":
        # local (not periodic) strength with rho*T(log b)/k=1
        b=J(2*(-1/rho.scalar(0)).integral().exp())
    else:
        raise ValueError(kind)
    for i in range(XCAP):
        l=1/(b*rho)
        k=(C*S.dt()-S*C.dt())/a
        ds=l.dt()/a
        db=b*l*k-(pp+A*A.dx()/(rho*rho))/b
        for z,v in [(rho,-l*S),(a,-l*k*a),(C,-S*ds),(S,C*ds),(b,db)]:
            z.v[(i+1,0,0)]=v.scalar(i)/(i+1)
    assert (C*C+S*S-1).vanishes(XCAP)
    assert (rho.dt()-a*C).vanishes(XCAP)
    return a,b,1/(b*rho),rho,A

def full_rows(a,b,l,rho,A):
    """Start from L_v diag(l^2,a^2,rho^2) in (x,t,phi).
    Here e=d_t, s=u_x, w=(h_x + A u_xx) without the shift in the proof.
    Use commuting partial derivatives in x,t throughout."""
    L=A/b
    pitch=a*L/(rho*rho)
    f=y-L*u                        # v=(d/l,f/a,u)
    # Tangential strain, normal strain and divergence in coordinate slots
    Gpp=2*rho*(rho.dx()*d/l+rho.dt()*f/a+rho*D*u)
    ut=(-a*D*f-pitch*Gpp)/(rho*rho)
    ft=-d*a.dx()/l-pitch*(rho*rho*ut+a*D*f)/(2*a)
    yt=ft+L*ut+L.dt()*u
    ht=-pitch*D*h
    yx=(f*a.dx()-l*e+d*l.dt()-pitch*l*D*d-a*h/b)/a + L.dx()*u
    dx=-(a.dx()/a+rho.dx()/rho)*d-l/a*(ft+(l.dt()/l+rho.dt()/rho)*f)-l*D*u
    pure_x=[yx,dx,s]
    pure_t=[yt,e,ut]
    # (y_x)_t=(y_t)_x solves for e_t, then e_x=(d_x)_t and s_t=(u_t)_x
    et=(yt.dx()+yt.replace(pure_x)-yx.dt()-yx.replace(pure_t)-yx.coeff(7)*ht)/yx.coeff(4)
    ex=dx.dt()+dx.replace(pure_t)
    st=ut.dx()+ut.replace(pure_x)
    assert (et.coeff(5)-A*et.coeff(7)).vanishes(3)
    # w_t and r_t from their definitions. No division by A in the relations.
    qu=-a/(b*rho*rho)*D+2*L/(b*rho*rho)*rho.dt()/rho
    assert (st.coeff(5)-A*qu).vanishes(3)
    wt=ht.dx()-a/(b*rho*rho)*D*r+A*(st.dx()+st.replace(pure_x+[ex]))+st.coeff(5)*w+(st.coeff(7)-qu)*r
    rt=A*ht.dx()-pitch*D*r
    M=[yt,e,ut,et,st,wt,ht,rt]
    # Constraint from the remaining commutator (e_t)_x=(e_x)_t
    C=et.dx()+et.replace(pure_x+[ex])+et.coeff(7)*w-ex.dt()-ex.replace(M)
    rows=[]
    for i in range(8):
        rows.append(C)
        if i<7: C=C.dt()+C.replace(M)
    return rows

def determinant(rows):
    # Fraction-free elimination over Q[D], no evaluation/interpolation.
    R=[list(row) for row in rows]
    last=Polynomial([1])
    sign=1
    for i in range(7):
        k=next((j for j in range(i,8) if R[j][i]),None)
        if k is None: return Polynomial()
        if k!=i:
            R[k],R[i]=R[i],R[k]
            sign=-sign
        pivot=R[i][i]
        for j in range(i+1,8):
            for h0 in range(i+1,8):
                val=R[j][h0]*pivot-R[j][i]*R[i][h0]
                R[j][h0],remainder=divmod(val,last)
                assert not remainder
        last=pivot
    return sign*R[-1][-1]

def flux_determinant(rows,order):
    """Taylor coefficients in x over Q[D], via exterior products.
    This does not require a unit pivot on an exceptional joining leaf."""
    if not order:
        return [determinant([[row.entry(j) for j in range(1,9)] for row in rows])]
    partial={0:[Polynomial([1])]+[Polynomial() for _ in range(order)]}
    for row in rows:
        entries=[[row.entry(j,i) for i in range(order+1)] for j in range(1,9)]
        current={}
        for mask,minor in partial.items():
            for j,values in enumerate(entries):
                if mask & (1<<j): continue
                sign=(-1)**(mask>>j).bit_count()
                new=mask+(1<<j)
                if new not in current:
                    current[new]=[Polynomial() for _ in range(order+1)]
                for i,x0 in enumerate(minor):
                    for k in range(order+1-i):
                        current[new][i+k]+=sign*x0*values[k]
        partial=current
    return partial[255]

def predicted(a,b,l,rho,A,fast_order=0,slow_order=0):
    """Top coefficient by the two 4 x 4 factors of the proof only."""
    T=lambda f:f.dt()/a
    c=-l
    B=-1/(rho*rho)
    Ip=l/rho
    L=A/b
    omega=A*Ip
    k=-a.dx()/(a*l)
    t=T(rho)/rho
    z=rho.dx()/(rho*l)
    q=T(l)/l
    g=T(b)/b
    eta=L*omega
    St=q-t+eta*q/(1+eta)
    m=omega.dx()-l*k*omega
    f=c*(1+eta)
    beta=k-eta*z
    chi=(eta*t-g)/b
    J0=beta*f/c
    H=chi/c
    Delta=beta*J0-A*A*chi*chi*B
    ds=A*A*chi*H/Delta
    us=-A*beta*H/Delta
    p=2*eta*t
    Cd=c*B*(p-2*(q-t))
    Vu=B*(L.dx()+l*k*L)-2*omega*z*f-m
    aa=p+Cd*ds+Vu*us
    bb=A*(Vu*c*B*ds+Cd*f*us+Vu-m)
    # Fast cyclic rows
    ld=-4*(f*B*St*beta+m*A*chi*B)
    lu=-4*(f*B*St*A*chi+m*J0)
    Lrow=fmpq_mat([[0,ld.scalar(fast_order)[0],lu.scalar(fast_order)[0],0]])
    assert all(ld.scalar(i)[0]==lu.scalar(i)[0]==0 for i in range(fast_order))
    Mf=fmpq_mat([[0,beta.at0(),(A*chi).at0(),0],[0,0,0,1],
                  [B.at0(),0,0,0],[0,(A*chi*B).at0(),J0.at0(),0]])
    fast=fmpq_mat([(Lrow*Mf**i).tolist()[0] for i in (3,4,5,6)]).det()
    # Slow derivative determinant
    row=[J0,H,J(0),J(0)]
    rows=[]
    for i in range(4):
        rows.append([a0.at0() for a0 in row])
        q0,q1,q2,q3=row
        row=[T(q0)+aa*q0+bb*q1,T(q1)+p*q1,T(q2)+Ip*q0-A*m*q3,T(q3)+Ip*q1]
    slow=fmpq_mat(rows).det()
    if A.at0()==0:
        # Separate geometrical formula (21), including its sign in (s,w,h,r).
        F=H/J0
        dot=lambda u:T(u)/Ip
        G=(T(F)+A*m*F*F)/Ip
        assert all(not any(G.scalar(i)[k] for k in range(6)) for i in range(slow_order))
        G1=J(G.scalar(slow_order))
        ss=-(J0**4*Ip**6*(3*dot(G1)**2-2*G1*dot(dot(G1)))).at0()
        if not slow_order: assert slow==ss
        else:
            assert slow==0
            slow=ss
    # e_old=e_t/a+omega D d and the shifts in s,w are triangular.
    # C_old=a^(-2) C_new. Each additional P gives a further 1/a.
    return a.at0()**43*fast*slow

def test():
    for case in [
        ("ordinary",0,0,0,-1),
        ("ordinary",0,3,2,-1),
        ("ordinary",0,0,-1,-3),
        ("ordinary",1,-2,1,0),
        ("shear",0,0,0,-1),
        ("ratio",0,1,0,2)
    ]:
        jets=geometry(*case)
        rows=full_rows(*jets)
        i=int(case[0]=="shear")
        j=int(case[0]=="ratio")
        depth=4*i+2*j
        assert XCAP>=depth+3
        polys=flux_determinant(rows,depth)
        lead=predicted(*jets,fast_order=i,slow_order=j)
        assert all(poly.degree()<=21 for poly in polys)
        assert all(poly[21]==0 for poly in polys[:-1])
        assert polys[-1][21]==lead and lead,(case,polys[-1][21],lead)
        # Rigid translations and rotations have angular modes 0, +/-1.
        # Check the corresponding multiplicities on these samples.
        for poly in polys:
            _,rem=divmod(poly,Polynomial([0,0,1,0,2,0,1]))
            assert not rem, (case,rem)
        digest=hashlib.sha256()
        for poly in polys:
            digest.update((",".join(str(z) for z in poly.coeffs())+"\n").encode())
        print(case,"degrees by flux order",[p.degree() for p in polys],
              "top first nonzero at",depth,"exact match",
              "rigid-motion factors OK","sha256",digest.hexdigest(),flush=True)
    print("all full determinant checks passed",flush=True)

if __name__=="__main__":
    print("Taylor caps x,t (inclusive)",XCAP,ctx.cap-1,flush=True)
    test()
