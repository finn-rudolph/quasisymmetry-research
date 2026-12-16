"""X250 §5. Reconstruct PressureSources and PressureShape with full Laurent
coefficients, without importing any table generator. Compare only at the end.
swarm/sw run X250 swarm/X250/review/half_shape.py
"""
from pathlib import Path
from math import inf
from collections import Counter
from flint import fmpq_mpoly_ctx
import re

names=['s','k','h','w','r','A','I2','I4','I6','j2','j4','p','p2','p4']
names+=['b%d%d'%(m-j,j) for m in range(2,6) for j in range(m+1)]
ctx=fmpq_mpoly_ctx.get(names,ordering='lex')
s,k,h,w,r,A,I2,I4,I6,j2,j4,p,p2,p4=ctx.gens()[:14]
g=dict(zip(names,ctx.gens()))
zero,one=ctx.constant(0),ctx.constant(1)
face=s*s+k*k+h*h-2*A
kinv,winv=k*h-1,w*r-1

def normal(f):
    return ((f%face)%kinv)%winv

def D(f):
    return w*((k-h**3)*f.derivative('s')-s*f.derivative('k')+s*h*h*f.derivative('h'))

def power(m):
    return int(m[0]+m[1]-m[2])

# Exact coefficients throughout. Track what would be known at two widths.
track=False
widths=(6,4)
class Entry:
    def __init__(self,f,errs=None):
        self.f=normal(f)
        if not track:return
        degree=max(map(power,self.f.monoms()),default=-inf)
        self.info=[]
        for idx,width in enumerate(widths):
            prior=-inf if errs is None else errs[idx]
            top=max(degree,prior)
            tail=max(prior,top-width)
            self.info.append((top,tail))
            if tail!=-inf:
                kept={power(m) for m in self.f.monoms() if power(m)>tail}
                assert len(kept)<=width//2 and len({t%2 for t in kept})<=1
    def __bool__(self):
        return self.info[0][0]!=-inf or self.info[1][0]!=-inf if track else bool(self.f)
    def __add__(self,b):
        return Entry(self.f+b.f,[max(x[1],y[1]) for x,y in zip(self.info,b.info)] if track else None)
    def __mul__(self,b):
        return Entry(self.f*b.f,[max(x[0]+y[1],x[1]+y[0]) for x,y in zip(self.info,b.info)] if track else None)
    def scale(self,a):
        return Entry(self.f*a,[x[1] for x in self.info] if track else None)
    def deriv(self):
        return Entry(D(self.f),[x[1] for x in self.info] if track else None)

def atom(f,i=0,j=0):return {(i,j):Entry(f)}
def exact(T):return {key:Entry(a.f) for key,a in T.items()}
def plus(*terms):
    out={}
    for x in terms:
        for e,a in x.items():
            out[e]=out[e]+a if e in out else a
    return {e:a for e,a in out.items() if a}
def scale(T,c):return {e:a.scale(c) for e,a in T.items()}
def sub(T,U):return plus(T,scale(U,-1))
def part(T,m):return {e:a for e,a in T.items() if sum(e)==m}
def coeff(T,i,j):return T.get((i,j),Entry(zero)).f
def shift(T,i,j):return {(x+i,y+j):a for (x,y),a in T.items()}
def mul(T,U,m=5):
    out={}
    for (i,j),a in T.items():
        for (t,l),b in U.items():
            if i+j+t+l<=m:
                key=i+t,j+l
                y=a*b
                out[key]=out[key]+y if key in out else y
    return {e:a for e,a in out.items() if a}
def du(T):return {(i-1,j):a.scale(i) for (i,j),a in T.items() if i}
def dv(T):return {(i,j-1):a.scale(j) for (i,j),a in T.items() if j}
def iv(T):return {(i,j+1):a.scale(one/(j+1)) for (i,j),a in T.items()}
def rot(T):return sub(shift(dv(T),1,0),shift(du(T),0,1))
def dot(x,y,m):return plus(*(mul(a,b,m) for a,b in zip(x,y)))
def deriv(T):return {key:a.deriv() for key,a in T.items()}

# Defs/PressureSources. Only homogeneous degrees through five matter.
q=plus(atom(one,2,0),atom(one,0,2))
qq=mul(q,q)
b=plus(atom(one,1,0),*(atom(g['b%d%d'%(i-j,j)],i-j,j) for i in range(2,6) for j in range(i+1)))
inv=z=atom(one)
for a in range(1,6):
    z=mul(z,b)
    inv=plus(inv,scale(z,(-1)**a*(a+1)))
def mean2(T):return (coeff(T,2,0)+coeff(T,0,2))/2
def mean4(T):return (3*coeff(T,4,0)+coeff(T,2,2)+3*coeff(T,0,4))/8
comb=sub(atom(one),scale(q,p/2))
comb=plus(comb,scale(qq,(2*j2*I2-p2-p*mean2(mul(inv,comb)))/4))
density=mul(inv,comb)
speed=plus(atom(2*w),scale(q,j2),scale(qq,j4))
angle=plus(atom(I2),scale(q,I4),scale(qq,I6))
longitudinal=sub(comb,mul(q,mul(speed,angle)))
center=sub(sub(sub(density,atom(one)),scale(q,mean2(density))),scale(qq,mean4(density)))
f=mul(plus(atom(p),scale(q,p2),scale(qq,p4)),center,4)
a1,a2,a3,a4=[rot(part(f,i)) for i in range(1,5)]
anginv=plus(scale(a1,-1),scale(a2,-one/4),scale(plus(scale(a3,10),rot(rot(a3))),-one/9),
            scale(plus(scale(a4,20),rot(rot(a4))),-one/64))
rad=mul(sub(atom(r/2),scale(q,j2*r*r/4)),anginv,4)
tau=I2-w*(A+h*h)

# Defs/PressureShape. All three components stored as ordinary transverse maps.
def xl(Y):
    x,y,z=Y
    return (sub(plus(deriv(x),mul(atom(k),z)),mul(atom(tau),y)),
            plus(deriv(y),mul(atom(tau),x)),sub(plus(atom(one),deriv(z)),mul(atom(k),x)))
def field(Y):
    return tuple(plus(v,mul(speed,rot(t))) for v,t in zip(xl(Y),Y))
def pressure(X):
    W=field(X)
    return (sub(dot(W,map(du,X),5),mul(density,sub(shift(rad,1,0),shift(angle,0,1)))),
            sub(dot(W,map(dv,X),5),mul(density,plus(shift(rad,0,1),shift(angle,1,0)))))
def minors(Z):
    u,v=list(map(du,Z)),list(map(dv,Z))
    return [sub(mul(u[i],v[j],4),mul(u[j],v[i],4)) for i,j in ((1,2),(2,0),(0,1))]

def shape():
    global track,density,speed,angle,longitudinal,rad
    X=atom(h,1,0),plus(atom(-s,1,0),atom(k,0,1)),{}
    for m in range(2,6):
        pu,pv=pressure(X)
        Euler=plus(shift(pu,1,0),shift(pv,0,1))
        Y=X[0],X[1],sub(X[2],scale(part(Euler,m),one/m))
        ar,wi=xl(Y),field(Y)
        if m==5:
            track=True
            Y,ar,wi=[tuple(map(exact,u)) for u in (Y,ar,wi)]
            density,speed,angle,longitudinal,rad=map(exact,(density,speed,angle,longitudinal,rad))
        lon=part(sub(dot(wi,ar,m),mul(density,longitudinal,m)),m)
        Z=plus(Y[0],mul(atom(h/2),lon)),Y[1],Y[2]
        jac=part(sub(dot(minors(Z),ar,m-1),density),m-1)
        bf=Z[0],sub(Z[1],mul(atom(k),iv(jac))),Z[2]
        pu,pv=pressure(bf)
        if m==5:
            curl=scale(sub({(0,0):pv[3,2]},{(0,0):pu[2,3]}),3)[0,0]
            assert curl.info==[(6,2),(6,4)]
            print('width 6,4 (degree,error)',curl.info)
            return curl.f/6
        om=sub(du(pv),dv(pu))
        free=coeff(om,m-2,1)*h*r/(2*m*(m-1))
        X=bf[0],plus(bf[1],atom(free,m,0)),bf[2]

def raw():
    src=Path('lean-pressure/QS/Proofs/QuarticRigidityHalfRaw.lean').read_text()
    src=src.split('def pC52_0 :')[1].split('theorem linC52')[0]
    assert ['pC52_0']+re.findall(r'def (pC52_\d+) :',src)==re.findall(r'pC52_\d+',src.split('List.flatten')[1])
    pairs=re.findall(r'Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)',src)
    assert len(pairs)==src.count('Int.')==3125
    env={0:A,1:w,2:I2,4:r,5:k*k,6:k*s,7:I6,8:p4,12:I2,13:I4,14:j2,15:j4,16:p,17:p2}
    for m in range(2,6):
        for j in range(m+1):
            env[20+6*(m-j)+j]=g['b%d%d'%(m-j,j)]
    total=zero
    for op,c,code in pairs:
        ds=int(code).to_bytes(64,'little')
        if 2*ds[5]+2*ds[6]-20<4:continue
        term=one*(int(c) if op=='ofNat' else -int(c)-1)
        for i,v in enumerate(ds):
            if v:term*=env[i]**v
        total+=term
    return normal(total*h**20)

if __name__=='__main__':
    f=shape()
    support=Counter((power(m),int(m[0])) for m in f.monoms() if power(m)>=4)
    print('C52, weight at least 4',support)
    assert support=={(4,0):90,(4,1):40,(6,0):6,(6,1):3}
    assert ctx.from_dict({m:c for m,c in f.to_dict().items() if power(m)>=4})*2160==raw()
    print('matches the projected raw C52, free profiles')
