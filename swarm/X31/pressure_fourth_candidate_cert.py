"""Validated existence and nonclosure of a new fourth-order axis candidate."""
import json,time
from pathlib import Path
import sympy as s
import mpmath as mp
from flint import arb,ctx

OUT=Path('swarm/X31/runs');mp.mp.dps=80;ctx.dps=100
A,r,x=s.symbols('A r x');syms=(A,r,x)
polys=[s.sympify(rec['poly']) for rec in json.loads((OUT/'pressure_double_reduced.json').read_text())]
fn=s.lambdify(syms,polys,'mpmath');jac=s.Matrix(polys).jacobian(syms)
jfn=s.lambdify(syms,jac,'mpmath')
seed=json.loads((OUT/'pressure_double_physical_candidates.json').read_text())[0]['center']
root=mp.findroot(lambda a,b,c:fn(a,b,c),tuple(mp.mpf(seed[k]) for k in ['A','r','x']),tol=mp.mpf('1e-75'))
centers=[mp.nstr(v,75) for v in root]
def evaluator(expr):
    terms=s.Poly(expr,*syms).terms()
    def f(vals):
        out=arb(0)
        for powers,c in terms:
            term=arb(int(c.p))/int(c.q)
            for val,p in zip(vals,powers):
                if p:term*=val**p
            out+=term
        return out
    return f
ff=[evaluator(p) for p in polys]
jj=[[evaluator(jac[i,j]) for j in range(3)] for i in range(3)]
c=[arb(v) for v in centers];radius=arb('1e-30')
box=[v+arb(0,radius) for v in c]
Ymp=jfn(*root)**-1
Y=[[arb(mp.nstr(Ymp[i,j],70)).mid() for j in range(3)] for i in range(3)]
image=[];contract=[]
for i in range(3):
    move=abs(sum((Y[i][k]*ff[k](c) for k in range(3)),arb(0)))
    e=sum((abs(arb(int(i==j))-sum((Y[i][k]*jj[k][j](box) for k in range(3)),arb(0))) for j in range(3)),arb(0))
    image.append(move+radius*e);contract.append(e)
assert all(z<radius for z in image) and all(z<1 for z in contract)
av,rho,xv=box;ov=xv.sqrt();alpha=(av+(av*av-1).sqrt()).sqrt()
a=alpha/ov;b=1/(alpha*ov)
assert av>1 and xv>0 and a>b and b>0 and a<9 and b<6 and abs(rho)<arb('1/2')

def trig(w,t,N):
    cc=[(w*t).cos()];ss=[(w*t).sin()]
    for n in range(N):cc.append(-w*ss[-1]/(n+1));ss.append(w*cc[-2]/(n+1))
    return cc,ss

# Analytic tail: on the complex disk R=1/2 about each real center,
# |k1|+|k2| <=2*a*exp(3/4)<40. Matrix infinity norm<40.
# Cauchy tail <=B exp(20)*(1/5)^(N+1)/(4/5), h=pi/32<1/10.
N=90;steps=16;h=arb.pi()/(2*steps);assert h<arb('1/10')
y=[arb(v) for v in [0,0,0,0,0,1,1,0,0,0,1,0]]
tailtotal=arb(0)
for step in range(steps):
    cm,sm=trig(rho-1,step*h,N);cp,sp=trig(rho+1,step*h,N)
    k1=[((a+b)*cm[n]+(a-b)*cp[n])/2 for n in range(N)]
    k2=[((a+b)*sm[n]+(a-b)*sp[n])/2 for n in range(N)]
    co=[y]
    for n in range(N):
        nxt=[co[n][j+3]/(n+1) for j in range(3)]+[arb(0)]*9
        for j in range(3):
            nxt[j+3]=sum((k1[l]*co[n-l][j+6]+k2[l]*co[n-l][j+9] for l in range(n+1)),arb(0))/(n+1)
            nxt[j+6]=-sum((k1[l]*co[n-l][j+3] for l in range(n+1)),arb(0))/(n+1)
            nxt[j+9]=-sum((k2[l]*co[n-l][j+3] for l in range(n+1)),arb(0))/(n+1)
        co.append(nxt)
    B=arb(1)
    while not all(abs(v)<B for v in y):B*=2
    tail=B*arb(20).exp()*arb('1/5')**(N+1)/arb('4/5');tailtotal+=tail
    y=[]
    for j in range(12):
        v=co[-1][j]
        for row in reversed(co[:-1]):v=v*h+row[j]
        y.append(v+arb(0,tail))
phase=rho*arb.pi()/2
direction=[-phase.sin()*y[j+6]+phase.cos()*y[j+9] for j in range(3)]
skew=-y[1]*direction[2]+y[2]*direction[1]
assert skew>0 or skew<0
out={'center':dict(zip(['A','r','x'],centers)),'radius':'1e-30',
     'newton_image':[str(v) for v in image],'contraction':[str(v) for v in contract],
     'omega':str(ov),'J':str(rho*ov),'a':str(a),'b':str(b),
     'half_period_skew':str(skew),'half_period_axis_dot':str(direction[0]),
     'tail_sum':str(tailtotal),'existence_certified':True,'nonclosure_certified':True}
(OUT/'pressure_fourth_candidate_cert.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out),flush=True)
print('CERTIFIED_NEW_FOURTH_ORDER_AXIS_EXISTS_AND_IS_NOT_CLOSED',flush=True)
