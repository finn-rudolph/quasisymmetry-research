"""Torsion known as a function of curvature.
T_i=(k d/dk)^i T. x=-nu sigma, P=p, w=p'.
"""
from flint import fmpq
from swarm.X87.boozer import AxisRing, Geometry, Sources

def make_axis(free=False):
    r=AxisRing("ki ni pi k nu x p w j".split()+[f"T{i}" for i in range(11)]+([f"p{i}" for i in range(3,11)] if free else []))
    g=r.g
    for name in "ki ni k nu".split():
        setattr(r,name,g[name])
    k,n,x,p,w,j,ki,ni,pi,T = (g[name] for name in "k nu x p w j ki ni pi T0".split())
    r.rules=[k*ki-1,n*ni-1,p*pi-1]
    r.sigma=-x*ni
    r.tau=g["I2"]+T-n*ki**2
    r.derivatives.update(k=k*(p-x),ki=ki*(x-p),x=x*x+n*n*(1-ki**4)+2*n*T*ki**2,p=w,w=j,pi=-pi**2*w)
    for i in range(10): r.derivatives[f'T{i}']=(p-x)*g[f'T{i+1}']
    r.last_jets.append("T10")
    if free:
        r.derivatives["j"]=g['p3']
        for i in range(3,10):
            r.derivatives[f'p{i}']=g[f'p{i+1}']
        r.last_jets.append("p10")
    return r

def export(free=False,mmax=3):
    r=make_axis(free)
    g=r.g
    field=Geometry(r,Sources(r))
    field.first()
    rows=field.level(2)
    Q=rows["Q2"]
    assert Q.derivative(r.idx["j"])==g["p"]*fmpq(8,3)
    if not free:
        r.derivatives['w']=r.red(g['j']-Q*g['pi']*fmpq(3,8))
        assert r.derivatives['w'].degrees()[r.idx['j']]<=0
        field=Geometry(r,Sources(r))
        assert field.level(2)['Q2']==0
        rows['F']=r.derivatives['w']
    for m in range(3,mmax+1):
        rows.update(field.level(m))
    if mmax>=3:
        rows["H"]=r.red(rows["Q3"]-2*r.sigma*(r.D(rows["C32"])-2*g["p"]*rows["C32"]))
    return r,rows

def rescale(r,f,w1,w2):
    """p->1/e, x->y/e, w->v/e^2, multiply by e^w1.
    Substitute y=1/l,v=z/l, multiply by l^w2 using the old names
    pi=e,p=l, w=z. Return (l,e) chart expression."""
    g=r.g
    d={}
    for mon,c in f.to_dict().items():
        m=list(mon)
        i,j,a,b=(r.idx[s] for s in ["pi","p","x","w"])
        m[i]=w1+m[i]-m[j]-m[a]-2*m[b]
        m[j]=w2-m[a]-m[b]
        assert m[i]>=0 and m[j]>=0
        m[a]=0
        assert tuple(m) not in d
        d[tuple(m)]=c
    return r.ctx.from_dict(d)
def group(r,f,**weights):
    d={}
    for mon,val in f.to_dict().items():
        w=sum(int(mon[r.idx[name]])*v for name,v in weights.items())
        d.setdefault(w,{})[mon]=val
    return {w:r.ctx.from_dict(d[w]) for w in sorted(d,reverse=True)}

def head(r,f,**weights):
    parts=group(r,f,**weights)
    return next(iter(parts.items()))

