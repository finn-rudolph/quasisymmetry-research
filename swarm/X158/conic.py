"""Exact Cartesian recurrence with the cubic present in the level-six shape."""
from swarm.X87.boozer import AxisRing,Geometry,Sources,PROFILES,series
from swarm.X151.ellipse_direct import Family
from flint import fmpq,fmpq_mpoly_ctx

pairs=['aC','bC','a2','b2','a4','b4']
def ring(m):
    r=AxisRing(["w","L","omi","k","om","A"]+pairs)
    w,L,oi,k,om,A=(r.g[s] for s in ("w","L","omi","k","om","A"))
    r.rules=[w*w-om**2*(2*A-k*k-L*L),L*k-1,oi*om-1]
    r.derivatives.update(w=om**2*(-k+L**3),k=w,L=-L**2*w)
    r.k,r.ki,r.nu,r.ni=k,L,m*om,oi/m
    r.sigma=L*w*oi
    r.tau=r.g["I2"]+(1-m)*om*A-om*L**2
    return r

def forced(r,m):
    src=Sources(r,dict(j2=0,j4=0))
    xi,eta=r.k**2-r.g['A'],-r.k*r.g['w']*r.g['omi']
    assert not r.red(r.D(xi)+2*r.g['om']*eta)
    assert not r.red(r.D(eta)-2*r.g['om']*xi)
    def term(j,h,key):
        d=int(m*h/2)
        assert 2*d==m*h
        a,b=r.g['a'+key],r.g['b'+key]
        for _ in range(d):
            a,b=r.red(a*xi-b*eta),r.red(a*eta+b*xi)
        assert not r.red(r.D(a)+h*r.nu*b)
        assert not r.red(r.D(b)-h*r.nu*a)
        x,y=r.one,r.zero
        for _ in range(h):
            x,y=x*r.u-y*r.v,x*r.v+y*r.u
        f=r.red((x*a+y*b)*r.q**((j-h)//2))
        assert not r.red(r.D(f)+r.nu*r.angle(f))
        return f
    src.beta[3]+=term(3,1 if m==2 else 3,'C')
    if m==2:
        src.beta[4]+=term(4,2,'2')+term(4,4,'4')
    src.betaS={d:series(r,src.beta,src.S,d) for d in range(5)}
    return src

class Conic(Family):
    def __init__(self,j):
        self.mult=j
        self.r=r=ring(j)
        self.geo=Geometry(r,forced(r,j))
        self.geo.first()
        self.names=['Ai','omi','A','om']+PROFILES+pairs
        self.ctx=c=fmpq_mpoly_ctx.get(self.names)
        self.g=g=dict(zip(self.names,c.gens()))
        self.idx={t:i for i,t in enumerate(self.names)}
        self.rules=[g['Ai']*g['A']-1,g['omi']*g['om']-1]
        self.Z,self.U=c.constant(0),c.constant(1)
        self.sub=dict(g)
        self.eqs={}
        self.raw={}
        self.moves=[]

LOWER=[
    (('Q2',1,1),'b11'),(('C32',1,1),'c21'),(('Q2',2,0),'b02'),
    (('C32',2,0),'b20'),(('Q3',2,0),'c12'),(('Q2',0,0),'pp'),
    (('C32',0,0),'I4'),(('Q3',0,0),'c30')]
THIRD=[
    (('C43',4,0),'aC'),(('C42',4,0),'bC'),(('C43',0,0),'e13'),
    (('C42',1,1),'e31'),(('C43',1,1),'e04'),(('C42',0,0),'pp2'),
    (('C42',2,0),'e22'),(('Q4',2,0),'e40')]
FIRST=[
    (('C43',0,0),'aC'),(('C42',1,1),'e13'),(('C43',2,0),'e31'),
    (('C43',1,1),'e04'),(('C42',2,0),'bC'),(('Q4',2,0),'e22'),
    (('C42',0,0),'e40'),(('Q4',0,0),'pp2')]
FOURTH=[(('C52',8,0),'b4'),(('C52',7,1),'a4')]

def pivoted(m,level6=True):
    """m=n/omega. Every inverse is verified by multiplication in Family.pivot."""
    assert m in (fmpq(4,3),2)
    f=Conic(m)
    f.add(2)
    f.add(3)
    for key,name in LOWER:
        f.pivot(key,name)
    f.add(4)
    for key,name in (FIRST if m==2 else THIRD):
        f.pivot(key,name)
    assert not f.sub['aC']
    if m!=2:
        assert f.sub['bC']==4*f.g['om']**3/243
    if m==2 and level6:
        f.add(5,lambda key:key[0]=='C52' and key[1]>=4)
        for key,name in FOURTH:
            f.pivot(key,name)
        assert not f.sub['a4'] and not f.sub['b4']
    checked=0
    for key,h in f.raw.items():
        if key[0] in ('Q5','C52','C53','C54'):
            if not (key[0]=='C52' and key[1]>=4): continue
        # Revisit every retained original row after all substitutions.
        assert f.replace(h,f.sub)==f.eqs.get(key,f.Z)
        checked+=1
    print('rechecked all P5 and selected P6 coefficients',checked,flush=True)
    return f
