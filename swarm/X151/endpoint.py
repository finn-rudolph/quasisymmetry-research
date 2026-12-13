"""Arclength jet faces at k->0 and k->infinity. Exponents refer to k.
The same nominal derivative formula works at both ends. No inverse
of a component, speed, spin or norm occurs in forming the rows.
"""
from sympy import symbols, factor, I as J, prod, S, expand, cancel, Rational as rat
from fractions import Fraction as Fr
from functools import lru_cache
from speed import raw,group
from reduced import reduce,step
from fast_faces import sign
from zero_norm import coeff
a,b,c,X,Y,Z,P,n,d,B,K,m,r,t,g=symbols("a b c X Y Z P n d B K m r t g")
@lru_cache(maxsize=6)
def rows(signed=False):
    if signed==1:
        r,F=sign(*rows(False))
        e=r.g
        r.rules.extend([e['ki']*e['k']-1,e['ni']*e['nu']-1])
        return r,F
    if signed:
        r,F=rows(1)
        e=r.g
        h=dict(e)
        if signed in (2,4):
            h['x']=e['x']+e['J']*e['nu']*e['ki']**2
        if signed in (3,4):
            h['I2']=h['b11']=r.zero
        return r,{k:r.red(y.compose(*[h[t] for t in r.names])) for k,y in F.items()}
    ring,src=raw(3)
    F=reduce(ring,src)
    F['M']=step(ring,F)
    del F['H']
    return ring,F
def weights(signed,ax,speed,p,q,k=1):
    w=dict(k=k,ki=-k,x=ax)
    for key,h in zip(("R","q") if signed else ("P","T"),(p,q)):
        w.update({key+str(j):h+j*speed for j in range(4)})
    return w
def env(signed,speed,p,q,x0,y0,p0,q0):
    h=dict(k=1,ki=1,x=x0,nu=n,ni=1/n,J=J,b11=B,pp=2+2*symbols('b02')-4*symbols('b20')-d)
    for key,j,u in zip(("R","q") if signed else ("P","T"),(p,q),(p0,q0)):
        for l in range(4):
            h[key+str(l)]=u
            u=u*(j+l*speed)*y0
    return h
def top(tag,signed,sg,at):
    ring,F=rows(signed)
    grades=group(ring,F[tag],**weights(signed,*at))
    high=(max if sg>0 else min)(grades)
    return high,grades[high]
def facial(tag,signed,sg,at,args):
    ring,F=rows(signed)
    hi,h=top(tag,signed,sg,at)
    f=coeff(ring,h,env(signed,*args))
    return hi,f

def on_cone(name,signed,sg,vertices,rays,args,show=True):
    """Exact initial value for every interior exponent in conv(vertices)+cone(rays).
    Vertex/ray coordinates are weights of x, D, p, T (last two R,q in
    signed charts). A nonempty intersection proves that the largest
    exponent is affine on the cone. At k=0 take smallest exponents.
    """
    ring,F=rows(signed)
    faces=None
    bounds=[]
    for vec in [(*v,1) for v in vertices]+[(*v,0) for v in rays]:
        order,layer=top(name,signed,sg,vec)
        bounds.append(order)
        mon=set(layer.monoms())
        faces=mon if faces is None else faces&mon
    assert faces,(name,signed,sg,vertices,rays,bounds)
    h=ring.ctx.from_dict({key:val for key,val in F[name].to_dict().items() if key in faces})
    f=coeff(ring,h,env(signed,*args))
    if show:print(name,'bounds',bounds,'terms',len(h),'value',f,flush=True)
    return f
