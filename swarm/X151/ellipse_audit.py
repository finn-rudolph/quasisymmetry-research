"""Two recurrence checks on both moving geometries, including both quartic modes.
Use M23/X31 shapes, then rebuild E1 and E2 with a fresh free shape, all profiles
and transported quartic terms. Remove that shape by solving E2 directly.
Compare the ten symbolic rows to the X87-based calculation.
"""
from flint import fmpq
from swarm.X31.pressure_ellipse_class import EngineEllipse
from engine_g0_5 import EngineG05
from quartic_cert import forced
from m23_local import HomogeneousEngine

class Other(EngineEllipse):
    Tinv4=EngineG05.Tinv4
    Bforms=EngineG05.Bforms
    setB=EngineG05.setB
    reconstruct=HomogeneousEngine.reconstruct
    def __init__(self,mult):
        self.mult=mult
        super().__init__(frequency=True,D_one=True,fifth=True)
    def red(self,f):
        # nu and nui are formal generators in the original engine.
        old=f
        while True:
            f=super().red(f)
            f=divmod(f,self.g['nu']-self.mult*self.g['om'])[1]
            f=divmod(f,self.g['nui']-self.g['omi']/self.mult)[1]
            if f==old:return f
            old=f

def explicit(r,mult):
    g=r.g
    x=r.k**2-g['A']
    y=-r.k*g['w']*g['omi']
    d=g['A']**2-1
    u,v=r.u,r.v
    cosine={1:x,2:2*x**2-d,4:8*x**4-8*d*x**2+d**2}
    sine={1:y,2:2*x*y,4:4*x*y*(2*x**2-d)}
    pc={2:u**4-v**4,4:u**4-6*u*u*v*v+v**4}
    ps={2:2*u*v*(u*u+v*v),4:4*u*v*(u*u-v*v)}
    h=r.zero
    for m in (2,4):
        j=m*mult//2
        c,s=cosine[j],sine[j]
        h+=g['p'+str(m)]*(c*pc[m]+s*ps[m])
        h+=g['q'+str(m)]*(c*ps[m]-s*pc[m])
    assert not r.red(r.D(h)+r.nu*r.angle(h))
    return r.red(h)

def audit(mult):
    r,Y,unused=forced(mult)
    e=Other(mult)
    e.setB()
    e.first_order()
    g=r.g
    mute=dict(p2=0,q2=0,p4=0,q4=0)
    env={**g,'k1':g['w'],'k0':r.k,'nu':r.nu,'nui':r.ni,'D':r.one}
    subs=[env[k] for k in e.names]
    def imp(p):return r.red(p.compose(*subs,ctx=r.ctx))
    assert imp(e.tau)==r.tau and imp(e.sig)==r.sigma
    assert not e.terminal(2)
    for lev in range(2,6):
        c,q=e.level(lev)
        rows={f'C{lev}{i}':c[i] for i in range(2,lev)}
        rows[f'Q{lev}']=q
        for nm,r0 in rows.items():
            u=imp(r0)
            assert u==Y[nm].subs(mute),nm
            print('M23 match',mult,nm,len(u),flush=True)
    # Construct every required scalar coefficient by direct series products.
    B={0:r.one,**{j:imp(f) for j,f in e.Bforms().items()}}
    B2=[sum(B[j]*B[i-j] for j in range(i+1)) for i in range(5)]
    inverse=[r.one]
    for i in range(1,5):
        inverse.append(-sum(B2[j]*inverse[i-j] for j in range(1,i+1)))
    q=r.q
    h2=-g['pp']/2
    h4=g['j2']*g['I2']/2-(g['pp']*(fmpq(3,2)-g['b20']-g['b02']+h2)+g['pp2'])/4
    H={0:r.one,2:q*h2,4:q**2*h4}
    S=[sum(f*inverse[i-j] for j,f in H.items() if i>=j) for i in range(5)]
    assert S==[imp(e.S[i]) for i in range(5)]
    beta={j:imp(e.beta[j]) for j in range(5)}
    beta[4]+=explicit(r,mult)
    IS6=g['I2']*q*S[4]+g['I4']*q*q*S[2]+g['I6']*q**3
    bS4=sum(beta[j]*S[4-j] for j in range(5))
    # Direct E5 at degrees 1..4, disregarding the flux-average constant.
    for i in range(1,5):
        rhs=g['pp']*S[i]
        if i>=2:rhs+=q*(g['pp2']*S[i-2]-g['j2']*r.angle(beta[i-2]))
        if i%2==0:rhs-=r.mean(rhs,i)*q**(i//2)
        assert not r.red(r.D(beta[i])+r.nu*r.angle(beta[i])-rhs)
    V={j:[imp(z) for z in e.V[j]] for j in range(1,6)}
    V[5][1]+=(g['F']-imp(e.f[5]))*r.u**5
    def dot(A,B):return r.red(sum(r.red(x*y) for x,y in zip(A,B)))
    D={}
    for j in range(1,6):
        x,y,z=V[j]
        F=[r.D(x)-r.tau*y+r.k*z,r.D(y)+r.tau*x,r.D(z)-r.k*x]
        D[j]=[r.red(F[i]+r.nu*r.angle(V[j][i])) for i in range(3)]
        for l,io in [(2,g['j2']),(4,g['j4'])]:
            if j<=l:continue
            D[j]=[r.red(d+io*q**(l//2)*r.angle(V[j-l][i])) for i,d in enumerate(D[j])]
    z6=r.red(q*bS4-sum(j*dot(D[6-j],V[j]) for j in range(1,6)))/6
    residual=r.angle(z6)-IS6
    for j in range(1,6):
        residual+=dot(D[6-j],[r.angle(p) for p in V[j]])
    t,rem=divmod(r.red(residual),q)
    assert not rem
    c=[r.coeff(t,4-i,i) for i in range(5)]
    assert t==sum(f*r.u**(4-i)*r.v**i for i,f in enumerate(c))
    assert c[1].derivative(r.idx['F'])==-10*r.nu*r.k/3
    f=r.red(g['F']+3*c[1]*r.ni*r.ki/10)
    assert f.degrees()[r.idx['F']]<=0 and f.degrees()[r.idx['Fp']]<=0
    assert f.subs(mute)==imp(e.f[5])
    values={**g,'F':f,'Fp':r.D(f)}
    def sol(p):
        return r.red(p.compose(*[values[k] for k in r.names]))
    assert not sol(c[1])
    rows={f'C5{i}':sol(c[i]) for i in range(2,5)}
    rows['Q5']=r.red(4*r.nu*sol(c[0]))
    for key,h in rows.items():
        assert h==Y[key],(key,len(h-Y[key]))
        print('direct E1,E2 and E5 with all quartic modes',mult,key,len(h),flush=True)

if __name__=='__main__':
    for mult in [1,2]:audit(mult)
    print('M23_X31_AND_DIRECT_QUARTIC_TERMINAL_MATCH',flush=True)
