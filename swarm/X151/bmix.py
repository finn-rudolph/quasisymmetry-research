"""Mixed curvature poles with a bounded half-speed residue."""
from bounded5 import *
from infty_series import Infinity
from fast_hard import begin,fast
from lin_mix import syexpr
from sympy import Rational as rat
from indicial import fac
from contextlib import redirect_stdout
import io
n,d,C,W,b,H,F,Z,N,L=sy.symbols('nu d C W b20 H F Z N L')
I,j2,c12,t,b02,S=sy.symbols('I2 j2 c12 t b02 S')
def num(f):
    u,v=sy.cancel(f).as_numer_denom()
    assert v.free_symbols<={n} and len(sy.Add.make_args(v))==1,v
    return sy.factor(u)
def exp(a,h):
    return coeff(a,h,dict(ni=1/n,I2=W/n,c12=(C-3*b)/4,j2=n*H,t=L/n,I4=F/n))
def conv(u):
    q=sy.Poly(sy.expand(u),n)
    vals=q.as_dict()
    assert len(set(i[0]%4 for i in vals))<=1
    return sum(v*N**(i[0]//4) for i,v in vals.items())
def partners(src,j=0):
    if j==3:
        from mix_profile import fbase
        m,f3,f4=fbase(src)
        d0=sy.S(7)
        mp={d:d0,I:W/n,j2:n*H,c12:(C-3*b)/4,t:L/n}
        eq=[sy.factor((m-c12-rat(1,12)).subs(mp))]+[conv(num(p.subs(mp))) for p in [f3,f4]]
        eq+=[4*H-2*W-d0+1]
        mat,v=sy.linear_eq_to_matrix(eq,[H,W,C,L])
        assert mat.det() and not mat.det().free_symbols
        sol=dict(zip([H,W,C,L],mat.inv()*v))
        sol[d]=d0
        print('fast',sol,flush=True)
        return sol,[]
    a=Infinity(j,3,src)
    g=a.g
    a.replace(dict(b11=a.zero,b02=g['b20']))
    d0=sy.Rational(str(a.D))
    m=a.pivot(a.evaluate(0)['M'],'c30')
    dm=sy.factor(exp(a,m-g['c12'])-rat(1,12))
    a.replace(dict(c30=m))
    y=a.step(1,0)
    assert not any(y.values())
    z=num(exp(a,a.U[1]-g['t']))
    eq=[dm,4*H-2*W-d0+1,z]
    mat,v=sy.linear_eq_to_matrix(eq,[H,W,C])
    assert mat.det() and not mat.det().free_symbols
    sol=dict(zip([H,W,C],mat.inv()*v))
    sol[d]=d0
    y=a.step(2,0)
    residual=[]
    for key in ("M","C43"):
        u=sy.factor(exp(a,y[key]).subs(sol))
        residual.append(conv(num(u)))
    print('tilt',j,sol,'extra',residual,flush=True)
    return sol,residual
def half(src,Nmax=2):
    a=Slow(1,src,Nmax)
    g=a.g
    h=a.evaluate(0)
    h=a.solve(h,'M','c30',0)
    h=a.solve(h,'C','H',0)
    assert not any(h.values())
    a.replace(dict(c12=(g["C"]-3*g["b20"])/4,I4=g["F"]*g["ni"]))
    out={}
    for j in range(1,Nmax+1):
        a.extend()
        h=a.evaluate(j)
        for k,t0 in [('Ric','X'),('Q','V'),('C','U')]:
            if h[k].derivative(a.idx[t0]):h=a.solve(h,k,t0,0,False)
        if j in (2,3):
            l='X' if j==2 else 'V'
            u='A' if j==2 else 'P'
            a.replace({l:g[u]})
            h=a.plug(h,{l:g[u]})
        for k,t0 in h.items():
            if not t0:continue
            print('half',j,k,len(t0),[(j,int(e)) for j,e in zip(a.names,t0.degrees()) if e>0],flush=True)
            e=syexpr(a,t0,N)
            print('  ',e if len(str(e))<640 else str(e)[:250],flush=True)
            out[j,k]=e
    return a,out
def run(Nmax=2):
    src=load(3)
    half(src,Nmax)
    src=(src[0],{k:u for k,u in src[1].items() if k in ('Q','C','M','C43')})
    for j in [3,0,1]:
        h=partners(src,j)
if __name__=='__main__':
    import sys
    run(*map(int,sys.argv[1:]))
