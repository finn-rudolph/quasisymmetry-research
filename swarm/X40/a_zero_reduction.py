# Last updated 2026-11-21 20:20 by X40
"""Exact restriction of the original L13 rows to a identically zero.
All output in X40. This uses the stored M25 row coefficients, not a second exporter.
"""
import pickle, math, hashlib
from flint import fmpq_mpoly_ctx
import sympy as S
path='swarm/M25/runs/stage6_real.pkl'
print('input',path,'sha256',hashlib.sha256(open(path,'rb').read()).hexdigest(),flush=True)
data=pickle.load(open(path,'rb'))
names=[f'{v}{j}' for v in 'khs' for j in range(5)]
ctx=fmpq_mpoly_ctx.get(names)
x=dict(zip(names,ctx.gens())); zero=ctx.constant(0)
images={f'a{j}':zero for j in range(5)}
images.update({n:x[n] for n in names if n[0] in 'kh'})
for j in range(5):
    images[f'g{j}']=4*sum((math.comb(j,r)*x[f'k{r}']*(x[f'h{j-r}']-x[f's{j-r}']) for r in range(j+1)),zero)
sym=S.symbols(' '.join(names))
for label in ('R1_im','T11_re','T11_im','D11_re','D11_im'):
    out=zero
    for mon,co in data['polys'][label].items():
        term=ctx.constant(co)
        for n,e in zip(data['names'],mon):
            if e: term*=images[n]**e
        out+=term
    expr=sum((S.Rational(str(co))*S.prod(v**e for v,e in zip(sym,mon)) for mon,co in out.to_dict().items()),S.Integer(0))
    fac=S.factor(expr)
    print(label,'terms',len(out),'factorization' if label=='R1_im' else 'top coefficients',fac if label=='R1_im' else {str(v):str(S.factor(S.diff(expr,v))) for v in sym if str(v) in ('k3','h3','s3') and S.diff(expr,v)!=0},flush=True)
# Independent transcription of the displayed E1 formula, restricted by hand to a=0.
k,h,s,kp,hp,sp=[dict(zip(names,sym))[z] for z in ('k0','h0','s0','k1','h1','s1')]
g=4*k*(h-s); gp=4*kp*(h-s)+4*k*(hp-sp)
S0=(-2*g*g*h*h+2*g*g*kp+8*g*h**3*k+24*g*h*k**3-4*g*h*k*kp
    +16*h**4*k*k-44*h*h*k**4+32*h*h*k*k*kp-20*k**6+36*k**4*kp-16*k*k*kp**2)
S1=-4*k*k*s*gp-4*g*k*(2*h*h-k*k-kp)*s-k*(g+8*h*k)*gp+2*k*(g*k+8*h*k*k)*hp+S0
E1=S.expand(2*k*k*g*sp-S1)
B=(-4*h**4-13*h*h*k*k+2*k*(3*h+s)*hp+20*h*k*k*s-2*k*(5*h+s)*sp
   -4*h*kp*s+5*k**4-9*k*k*kp+4*k*k*s*s+4*kp*kp-4*kp*s*s)
print('Independent displayed E1 / principal B:',S.cancel(E1/B),flush=True)
assert S.expand(E1-4*k*k*B)==0
print('Independent E1 restriction agrees: PASS',flush=True)
