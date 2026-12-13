"""All new profile directions on arbitrary moving jets, including pressure,
current, shear and the free shape. Also check the quintic two-point determinant.
"""
from swarm.X87.boozer import AxisRing,Geometry,Sources,STRENGTH
import sympy as sy
from math import comb

def matrix(r,m):
    g=r.g
    n,k,s,L=r.nu,r.k,r.sigma,r.ki
    u,v=r.u,r.v
    du=lambda p:p.derivative(r.idx['u'])
    dv=lambda p:p.derivative(r.idx['v'])
    d=m+1
    h=sum(g[f'h{j}']*u**(d-j)*v**j for j in range(d+1))
    strength=-dv(h)
    x=r.red(L*strength)
    y=r.red(k*(s*strength+du(h)))
    var={}
    phi=r.D(h)+n*r.angle(h)
    if m%2:
        j='j'+str(m-1)
        i='I'+str(m+1)
        pp='pp'+str(m-1)
        var.update({j:g[j]+g['ds'],i:g[i]+g['dc'],pp:g[pp]+g['dp']})
        phi+=g['ds']*r.q**(d//2)/d
        extra=-d*g['dc']*r.q**((m-1)//2)
    else:
        j='j'+str(m)
        pp='pp'+(str(m-2) if m>2 else '')
        var.update({j:g[j]+g['ds'],pp:g[pp]+g['dp']})
        strength-=g['dp']*r.q**(m//2)/m
        extra=-2*g['dp']*r.ni*u*r.q**(m//2-1)
    for j,key in enumerate(STRENGTH[m]):
        var[key]=g[key]+r.coeff(strength,m-j,j)
    p=Geometry(r,Sources(r))
    q=Geometry(r,Sources(r,var))
    p.first()
    q.first()
    # All differing terms in this subtraction use only V1 of the lower shapes.
    X,Y,Z=q.shape(m,p)
    assert not Z and X==x and Y==y-y.subs(dict(v=0))
    q.V[m]=(x,y,r.zero)
    for key,j in [('E1',m),('E3',m),('E4',m-1)]:
        assert getattr(p,key)(j)==getattr(q,key)(j)
    z=r.red(d*(q.E2(d)-p.E2(d))-r.angle(q.E1(d)-p.E1(d)))
    actual,rem=divmod(z,r.q)
    assert not rem
    A,B,C=k*k,-s*k*k,L*L+s*s*k*k
    expected=r.red(A*du(du(phi))+2*B*du(dv(phi))+C*dv(dv(phi))+extra)
    assert actual==expected,(m,actual-expected)
    assert actual.degrees()[r.idx['kp']]<=0 and actual.degrees()[r.idx['sp']]<=0
    assert actual.derivative(r.idx['h0p'])==d*m*A*u**(m-1)
    assert actual.derivative(r.idx['h0'])==r.red(-d*n*m*((m-1)*A*u**(m-2)*v+2*B*u**(m-1)))
    print('variable curvature, tilt and all upper inputs',m,'terms',len(actual),flush=True)
def sylvester():
    A,B,C,a,b,c=sy.symbols("A B C a b c")
    def block(m):
        M=[]
        for i in [0,1]:
            v,w,t=[(A,B,C),(a,b,c)][i]
            for j in range(2,m):
                p=(sy.Rational(comb((m-1)//2,j//2),comb(m-1,j))
                   if not j%2 and not i else 0)
                M.append([0]*(j-2)+[v,2*w,t]+[0]*(m-j-1)+[-p])
        return sy.Matrix(M)
    S=block(4)[:,:-1]
    det=sy.factor(S.det())
    assert det
    print('homogeneous Sylvester 4x4',det,flush=True)
    D=sy.factor(block(5).det())
    print('quintic 6x6',D,flush=True)
    assert sy.cancel(D/(det*(a/3+c))) in (-1,1)
    # Functionals forced at indices 2,3,4 for m>=7.
    r=sy.Symbol('l',integer=True)
    for m in [2*r+1,2*r+2]:
        def ratio(j):
            return sy.factor((r-j)*(2*j+2)*(2*j+1)/((j+1)*(m-1-2*j)*(m-2-2*j)))
        h=sy.factor(ratio(2)-ratio(1))
        print('m',m,'difference of successive ratios',h,flush=True)
        assert sy.factor(h.as_numer_denom()[0]).subs(r,3)!=0
        assert not any(i>=3 for i in sy.Poly(h.as_numer_denom()[0],r).ground_roots())
def main():
    r=AxisRing(['L','ni','k','n','s','sp','kp','dc','ds','dp','h0p']+[f'h{i}' for i in range(7)])
    r.ki,r.ni,r.k,r.nu,r.sigma=(r.g[key] for key in ('L','ni','k','n','s'))
    g=r.g
    r.rules=[r.ki*r.k-1,r.ni*r.nu-1]
    r.derivatives.update(k=g['kp'],L=-g['kp']*r.ki**2,s=g['sp'],h0=g['h0p'])
    r.last_jets+=['kp','sp','h0p']
    r.tau=r.red(g['I2']-r.k**2*(g['sp']+r.nu*(1+r.sigma**2+r.ki**4))/2)
    for m in range(2,6):matrix(r,m)
    sylvester()
    print("MOVING_LIFT_CHECK_PASS",flush=True)
if __name__=='__main__':main()
