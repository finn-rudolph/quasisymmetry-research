"""Highest y coefficients on the cd=q0-1/(16t) threefold candidate, y=Dlog(t).

The highest velocity at y=infinity lies on a=0, u+v=eta=0. The level-3
condition eliminates the spin velocity with an invertible monomial coefficient.
Use exact Laurent polynomials in current t,c,q and the fixed profiles.
"""
from pathlib import Path
import argparse
import sys

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X73'))
from pole_symbols import RESIDUALS, PARAMS

NAMES=('t','ti','c','ci','q','qi','delta','di')+tuple(sorted(PARAMS))
R=fmpq_mpoly_ctx.get(NAMES)
G=dict(zip(NAMES,R.gens()))
Z=R.constant(0)
ONE=R.constant(1)
t,ti,c,ci,q,qi,delta,di=R.gens()[:8]
e=ti/16
d=q*ci
om,og,hh,ff=(G[k] for k in ('omF','omG','hF','hFF'))


def red(f):
    """Reduce the four explicit inverse pairs, never cancelling nonunits."""
    out={}
    for ex,co in f.terms():
        ex=list(ex)
        if '--remaining' in sys.argv:
            if ex[NAMES.index('omG')]: continue
            if ex[4] or ex[5]:
                co*=fmpq(-1,16)**ex[4] * (-16)**ex[5]
                ex[1]+=ex[4];ex[0]+=ex[5]
                ex[4]=ex[5]=0
        for j in (0,2,4,6):
            n=min(ex[j],ex[j+1])
            ex[j]-=n
            ex[j+1]-=n
        ex=tuple(ex)
        out[ex]=out.get(ex,0)+co
    return R.from_dict(out)


def expr(f):
    x=sp.sympify(str(red(f)).replace('^','**'),locals={k:sp.Symbol(k) for k in NAMES})
    return sp.factor(x.subs({sp.Symbol(k+'i' if k!='delta' else 'di'):1/sp.Symbol(k)
                             for k in ('t','c','q','delta')}))


# Under C3/k=0 the spin rate w=Dlog c is a quadratic in y.
A=8*(-e)+2*e+(4-om)*ti/4
a0=c+d-delta*t/2
b0=a0+delta*t
u0=-delta*t-2*(c-d)
# Constant term of C3/k in w,y from M126 Theorem 4.
C0=(16*e*(-hh+a0*a0+2*delta*t*c)-(c-d)*u0*ti+4*q*(b0-a0)*u0
    +4*q*(ti-hh)-8*q*(d*a0+c*b0)-2*(c*c+d*d)*ti
    +(17*(d*b0+c*a0)-23*(d*a0+c*b0))*ti/2+4*a0*b0*ti+(5*hh-ff)*ti
    -om*(a0*b0*ti+2*delta*(d-c))-og*(hh*(a0+b0)*ti+2*delta*(d*a0-c*b0)))
B=(-delta*og+4*e+om*ti+4*q-5*ti/2)*c-2*delta*e*t+hh*og*ti
B+=ci*(delta*og*q+16*e*e+4*e*q-e*ti+om*q*ti+4*q*q-5*q*ti/2)
P,Q,S=(red(-f*di*ti*qi/4) for f in (A,B,C0))
wy=(P,Q,S)
dy=(red(ONE/2+2*(c-d)*P),
    red(2*((c-d)*Q+d*e*qi-delta*t/2-a0)),
    red(2*((c-d)*S-hh+a0*a0+2*delta*t*c)))
uv=dict(Q=(P,Q,red(S+u0)),Qb=(-P,red(e*qi-Q),red(-S-u0)))


def Ec(f):return red(c*f.derivative(2)-ci*f.derivative(3))
def Et(f):return red(t*f.derivative(0)-ti*f.derivative(1)+e*(f.derivative(4)-qi**2*f.derivative(5)))


def norm_jets(n,mx):
    """Q_j/(Q y^{2j}) and its barred counterpart as series in y^{-1}."""
    out={}
    for pref,unit in [('Q',t*c),('Qb',d*ti)]:
        Qj=[ONE]+[Z]*n
        for j in range(mx+1):
            out[pref+str(j)]=[red(f*unit) for f in Qj]
            ext=[Z]*(n+1)
            for i,f in enumerate(Qj):
                if not f: continue
                cder=Ec(f)
                if i<n:ext[i+1]+=Et(f)
                for r in range(min(2,n-i)+1):
                    ext[i+r]+=wy[r]*cder+uv[pref][r]*f
                    if i+r<n:ext[i+r+1]+=(2*j-i)*dy[r]*f
            Qj=list(map(red,ext))
    return out


def calc(row,n):
    def wt(k):return 2*int(k.lstrip('Qb')) if k.startswith('Q') else int(k in ('g0','gb0'))
    terms=RESIDUALS[row]
    deg=lambda m:sum(wt(v)*i for v,i in m)
    top=max(deg(m) for _,_,m in terms)
    jet=max(int(k.lstrip('Qb')) for _,_,m in terms for k,i in m if k.startswith('Q'))
    vals=norm_jets(n,jet)
    vals.update(K0=[ONE],Kb0=[ti],u0=[ONE],ub0=[t],g0=[-ONE/2,a0],gb0=[-ti/2,red(b0*ti)])
    vals.update({k:[G[k]] for k in PARAMS})
    ans=[Z]*(n+1)
    for num,den,m in terms:
        off=top-deg(m)
        if off>n:continue
        prec=n-off
        prod=[R.constant(fmpq(num,den))]+[Z]*prec
        for k,h in m:
            if k=='I':
                assert h%2==int('_W' in row)
                prod=[x*(-1)**(h//2) for x in prod]
                continue
            for _ in range(h):
                vs=vals[k]
                prod=[red(sum((prod[i-j]*vs[j] for j in range(min(len(vs)-1,i)+1)),Z)) for i in range(prec+1)]
        for i,p in enumerate(prod):ans[i+off]+=p
    for i,v in enumerate(ans):
        f=red(v)
        if len(f)<120: print(row,'degree',top-i,'terms',len(f),expr(f),flush=True)
        else: print(row,'degree',top-i,'terms',len(f),flush=True)
    return top,list(map(red,ans))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('rows',nargs='*',default=['L4_W11','L4_H03'])
    ap.add_argument('--remaining',action='store_true',help='put q=-1/(16t), omega_G=0 before differentiating')
    ap.add_argument('--depth',type=int,default=1)
    ns=ap.parse_args()
    for k in ns.rows:calc(k,ns.depth)
