"""Exact positive controls from the analytic solutions in circles.md.
Compute flux and helical angle from the field, extract all profiles needed
by the ten rows, and substitute those profiles into the X87 exporter.
The two polynomial variables denote the Morse disk coordinates throughout.
"""
from flint import fmpq
from math import factorial
from swarm.X87.boozer import AxisRing,Sources,Geometry,PROFILES,STRENGTH
from functools import reduce

def run(C,sigma,n,pp):
    r=AxisRing([])
    U,V,q=r.u,r.v,r.q
    iu,iv=r.idx['u'],r.idx['v']
    def cut(p,b=6,a=0):
        return r.ctx.from_dict({e:c for e,c in p.to_dict().items() if a<=e[iu]+e[iv]<=b})
    def hom(p,j):return cut(p,j,j)
    def scalar(p):
        assert p.is_constant(),p
        return p.to_dict().get((0,)*len(r.names),fmpq(0))
    def coeff(p,j,i=0):return scalar(r.coeff(p,j,i))
    def mul(*polys):
        return reduce(lambda p,z:cut(p*z),polys,r.one)
    def power(f,j):return mul(*([f]*j))
    def binomial(unit,m):
        assert coeff(unit,0)==1
        y=z=r.one
        for j in range(1,7):
            z=mul(z,unit-1)*(m-j+1)/j
            y+=z
        return y
    def inv(p):
        x=coeff(p,0)
        return binomial(p/x,-1)/x
    def even(x):return sum((-1)**j*power(x,2*j)/factorial(2*j) for j in range(4))
    def odd(x):return sum((-1)**j*power(x,2*j+1)/factorial(2*j+1) for j in range(3))
    def average(f):
        return sum(r.mean(hom(f,2*j),2*j)*q**j for j in range(4))
    h=fmpq(1,2)
    k=1/C
    w0=C*n
    lam=pp/w0
    Tr=k**2*(1+sigma**2)+C**2
    D0=-w0*Tr-C**2*lam
    # Univariate Taylor series in t, with U a temporary generator.
    c=w0*C**2*even(U)
    b=w0*sigma/C*odd(U)
    rhs=-lam-mul(c+D0,inv(C**2+2*U))
    a=r.zero
    for j in range(5):a+=coeff(rhs-a,j)*U**(j+2)/((j+1)*(j+2))
    # Complete the square and revert a-b^2/(2c)=w0 U^2/2.
    dep=cut(a-mul(b,b,inv(c))/2)
    assert coeff(dep,2)==w0/(2*C**4)
    def unary(f,x):
        return sum(coeff(f,j)*power(x,j) for j in range(7))
    t=-C**2*U
    for j in range(2,6):t+=C**2/w0*coeff(unary(dep,t),j+1)*U**j
    assert unary(dep,t)==w0*U**2/2
    R=C*binomial(1+2*t/C**2,h)
    y=C-R
    z=mul(V,binomial(even(t),-h))/C-sigma*mul(odd(t),inv(even(t)))/C**3
    assert hom(y,1)==C*U and hom(z,1)==k*(V+sigma*U)
    chi=w0*q/2
    assert cut(unary(a,t)+mul(unary(b,t),z)+mul(unary(c,t),z,z)/2)==chi
    # Shape through degree five is sufficient, angular derivatives preserve degree.
    y,z=cut(y,5),cut(z,5)
    R=C-y
    jac=mul(y.derivative(iu),z.derivative(iv))
    assert coeff(jac,0)==1
    F=C*binomial(1+2*D0*chi/C**2,h)
    disk=cut(mul(F,inv(R),jac),4)
    mean=average(disk)
    # psi is the toroidal flux divided by 2pi. Q=2psi is the squared radius.
    Q=sum(hom(mean,2*j)*q/(j+1) for j in range(3))
    assert hom(Q,2)==q
    w=cut(w0*inv(mean),4)
    # Utheta=B dot position_theta on the meridian. The tangent speed is
    # w0/(R jac) in the physical polar angle of the Morse disk.
    speed=cut(w0*inv(mul(R,jac)),4)
    angular_metric=cut(r.angle(y)**2+r.angle(z)**2)
    Ut=mul(speed,angular_metric)
    I=average(Ut)
    Bsq=cut(mul(F,F,inv(R),inv(R))+mul(speed,speed,angular_metric),5)
    strength=cut(binomial(Bsq,h),5)
    assert hom(strength,1)==U
    # The helical angle is determined up to a function of flux.
    # dTheta/dtheta=(F disk/mean + w Utheta)/(F+wI).
    theta_prime=cut(mul(mul(F,disk,inv(mean))+mul(w,Ut),inv(F+mul(w,I))),4)
    assert average(theta_prime)==1
    angle=sum(r.primitive(hom(theta_prime,j),j) for j in range(1,5))
    assert r.angle(angle)==theta_prime-1
    ratio,rem=divmod(Q,q)
    assert not rem
    radius=binomial(ratio,h)
    u=cut(mul(radius,U*even(angle)-V*odd(angle)),5)
    v=cut(mul(radius,V*even(angle)+U*odd(angle)),5)
    assert cut(u*u+v*v)==Q
    assert cut(u*r.angle(v)-v*r.angle(u))==mul(theta_prime,Q)
    # Pull strength back without inverting a bivariate series. The first
    # derivative of the coordinate change is the identity.
    fit=r.one+u
    params={}
    for m in range(2,6):
        y=hom(strength-fit,m)
        for j,key in enumerate(STRENGTH[m]):
            params[key]=coeff(y,m-j,j)
            fit+=params[key]*mul(power(u,m-j),power(v,j))
    assert cut(fit-strength,5)==0
    def radial(f,m):
        rest=cut(f,m)
        co=[]
        for j in range(1+m//2):
            b=coeff(rest,2*j)
            rest-=b*power(Q,j)
            co.append(b)
        assert not cut(rest,m)
        return co
    G=radial(F/C,6)
    w0check,params['j2'],params['j4']=radial(w/C,4)
    I0,params['I2'],params['I4'],params['I6']=radial(I,6)
    params['pp'],params['pp2'],params['pp4']=radial(mul(lam+chi,w),4)
    assert w0check==n and I0==0 and params['pp']==pp and params['I2']==n*Tr/2
    if not pp:assert params['pp2']==w0*w0/2
    assert set(params)==set(PROFILES)
    print('control C sigma nu pp',C,sigma,n,pp,flush=True)
    print('G in arclength',G,flush=True)
    for cols in [STRENGTH[j] for j in range(2,6)]+[['I2','I4','I6','j2','j4','pp','pp2','pp4']]:
        print(' '.join(key+'='+str(params[key]) for key in cols),flush=True)
    # All profiles are fixed before running the recurrence.
    r.k,r.ki,r.nu,r.ni,r.sigma,r.tau=[r.ctx.constant(y) for y in (k,C,n,1/n,sigma,0)]
    src=Sources(r,params)
    assert G[0]==1 and all(scalar(src.Gcoef[2*j])==G[j] for j in range(1,4))
    e=Geometry(r,src)
    e.first()
    out={}
    for m in range(2,6):out.update(e.level(m))
    assert len(out)==10 and not any(out.values()),out
    print('all ten',list(out),'vanish',flush=True)
if __name__=='__main__':
    f=fmpq
    for point in [(f(1),f(0),f(1),f(1)),(f(2),f(1,2),f(-3,4),f(0)),(f(2,3),f(-2,5),f(3,5),f(-1,3))]:
        run(*point)
    print('ANALYTIC_CIRCLE_POSITIVE_CONTROLS_PASS',flush=True)
