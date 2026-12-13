"""Check C43 subtraction and all leading values for Theorem H, over Q.
Uses only the numerical coefficients in drop43.txt, never a solver's conclusion.
"""
import sys, hashlib
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly
from speed import raw,AxisRing,group
from reduced import reduce,step
from zero_norm import coeff,J,sy
from sympy import Rational as rat
from indicial import fac
n,k,t,r,d,g,v,Y,I,B,c30,c03,c21,b02,b20,j2=sy.symbols("n k t r d g v Y I2 b11 c30 c03 c21 b02 b20 j2")

def params():
    return dict(nu=n,ni=1/n,k=1,ki=1,pp=2-4*b20+2*b02-d)
def parse(r,tag):
    # Each jet line means D^j Q. A trailing string of i ones denotes D^i.
    ans={}
    path=Path(__file__).resolve().with_name(tag+".txt")
    for line in path.read_text().splitlines():
        if line.startswith("jet "):
            _,j,h=line.split(" ",2)
            key="Q"+"1"*int(j)
        else:
            key,h=line.split(" ",1)
            if not (key[:1] in ("Q","C","M") and set(key[1:])<=set("1")):continue
        assert "..." not in h
        ans[key]=ans.get(key,r.zero)+fmpq_mpoly(h,r.ctx)
    return ans
def lower(r,F,row,tag):
    jets=dict(F)
    for key,h in parse(r,tag).items():
        if key not in jets:
            for j in range(1,len(key)):
                name=key[:j+1]
                if name not in jets:jets[name]=r.D(jets[name[:-1]])
        row-=h*jets[key]
    return r.red(row)
def build(more=False):
    a,rows=raw(4)
    F=reduce(a,rows)
    F['M']=step(a,F)
    del F['H']
    F['N']=lower(a,F,rows['C43'],'drop43')
    if more:
        F['A']=lower(a,F,rows['C42'],'drop42')
        F['B']=lower(a,F,rows['Q4'],'dropQ4')
    print("rows",[(j,len(y)) for j,y in F.items()],flush=True)
    print("N sha256",hashlib.sha256(str(F['N']).encode()).hexdigest(),flush=True)
    return a,F

def top(a,f,w,degree):
    h=group(a,f,**w)
    assert max(h)==degree,(max(h),degree)
    return h[degree]
def signed(a,F):
    h=AxisRing(["J","ki","ni","k","nu","x"]+[f"R{i}" for i in range(9)]+[f"q{i}" for i in range(9)])
    e=h.g
    h.rules=[e["J"]**2+1]
    sub=dict(e)
    for i in range(9):
        sub[f'P{i}']=(e[f'R{i}']+e[f'q{i}'])/2
        sub[f'T{i}']=e['J']*(e[f'q{i}']-e[f'R{i}'])/2
    send=[]
    for j,name in enumerate(a.names):
        if name not in sub:
            assert all(z.degrees()[j]<=0 for z in F.values())
            send.append(h.zero)
        else:send.append(sub[name])
    return h,{name:h.red(f.compose(*send)) for name,f in F.items()}
def signcheck(a,F):
    h,P=signed(a,{"N":F["N"]})
    for dec in (1,2):
        fin=dec==1
        u=0 if fin else 1
        wt=dict(x=dec,k=u,ki=-u,**{f'R{i}':(i+1)*dec for i in range(9)},**{f'q{i}':2*u+(i-1)*dec for i in range(9)})
        env=params()
        env.update(J=J,x=1 if fin else 2*Y)
        if fin:env.update(k=k,ki=1/k)
        R=sy.S(2) if fin else 6*Y
        q=g*(k**2 if fin else 1)/R
        for i in range(9):
            env[f'R{i}']=R
            env[f'q{i}']=q
            R*=(i+1)*(1 if fin else 2*Y)
            q*=i-1 if fin else 2*i*Y
        y=coeff(h,top(h,P['N'],wt,5 if fin else 12),env)
        print("signed",dec,y,flush=True)
        if fin:
            y=fac(y.subs({g:-rat(10,57),d:rat(1,19),B:J*(rat(185,228)*k**2-I**2)/3}))
            assert y==rat(924,19)*k**2
        else:
            y=fac(y.subs({g:rat(5,16),d:rat(39,4)}))
            assert y==-rat(23328,5)*Y**5
        print("after E",y,flush=True)
def wg(x,c):
    return dict(k=1,ki=-1,x=x,**{f'P{i}':(i+1)*x for i in range(9)},**{f'T{i}':i*x+c for i in range(9)})
def multiple(a,F,pivot):
    z=F["M"]
    y=F["N"]
    u=fac(y.diff(pivot)/z.diff(pivot))
    w=fac(y-u*z)
    print("N/M multiplier",u,"difference",w,flush=True)
    return w
def large(a,F):
    # Pi=0 required here
    e=a.g
    sub=dict(e)
    sub["c03"]=e["c21"]+e["b11"]*(10*e["b02"]-8*e["b20"]+e["pp"])/4
    rows={j:a.red(F[j].compose(*[sub[i] for i in a.names])) for j in ('M','N')}
    A=dict(M=2,N=4)
    D=dict(M=2,N=3)
    for j,f in rows.items():
        for x in (0,1):
            for c in (0,1):
                top(a,f,wg(x,c),A[j]+D[j]*x)
    for x in (Fraction(1,2),1):
        # c=1 at the endpoint x=1 includes the weak bound, so t=0 is allowed
        for c in ((0,1) if x<1 else (1,)):
            env=params()
            X=sy.S.One if x<1 else Y
            U=v if x<1 else sy.S.One
            env.update(x=X)
            p=X*(U+1)
            T=t if c else 0
            for i in range(9):
                env[f'P{i}']=p
                env[f'T{i}']=T
                p*=(i+1)*X
                T*=X*(U*c+i)
            g0=(0 if x<1 else 4*Y**2)+(t*t if c else 0)
            d0=4+4*g0+4*(1+4*g0)*U
            out={}
            for j,f in rows.items():
                h=top(a,f,wg(x,c),A[j]+D[j]*x)
                out[j]=fac(coeff(a,h,env).subs(d,d0))
            z=multiple(a,out,j2)
            if x<1 and not c:
                assert sy.cancel(z-(rat(2,15)*(v+1)**2*(4*v+1)))==0
            if x<1 and c:
                w=fac(z.subs(t**2,(6+14*v+9*v*v)/(6+10*v)))
                print("after C",w,flush=True)
                assert sy.cancel(w-(-(v+2)*(3*v+2)*(320*v**4+1076*v**3+1367*v**2+780*v+168)/(10*(5*v+3)**2)))==0
            if x==1:
                w=fac(z.subs(t,0))
                print("t=0",w,flush=True)
                assert sy.cancel(w-(-rat(8,15)*Y**3*(9*Y**2+1)*(583*Y**2-5)))==0
                w=fac(z.subs(t*t,rat(29,16)-4*Y**2))
                print("t nonzero",w,flush=True)
                assert sy.cancel(w-(-rat(3,128)*Y**3*(57904*Y**2+3711)))==0
def bounded(a,F):
    # max weight remains the same on 0<=c<=1. Evaluate both c=1 and 0<c<1.
    for c in (1,Fraction(1,2)):
        env=params()
        X=J*n
        p=X*(1+r)
        env.update(x=X)
        T=t
        for i in range(9):
            env[f"P{i}"]=p
            p=0
            env[f"T{i}"]=T
            T*=X*r*c
        out={}
        for j in ('Q','M','N'):
            f=F[j]
            deg=2 if j!="N" else 4
            top(a,f,wg(0,0),deg)
            h=top(a,f,wg(0,c),deg)
            if c!=1:assert all(h.degrees()[a.idx[f"T{i}"]]<=0 for i in range(9))
            out[j]=coeff(a,h,env)
        B0=b20+J*B+r+rat(1,2)+(t*t*(1+4*r) if c==1 else 0)
        out={j:fac(y.subs(b02,B0)) for j,y in out.items()}
        assert not out["Q"]
        z=multiple(a,out,c30)
        if c==1:
            assert z.subs(r,-1)==0
            w=fac(z.subs(t*t,(9*r+4)/2))
            print("after C",w,flush=True)
            assert sy.cancel(w-(2*J*n**3*(r+1)**2*(3*r+2)*(16*r+7)/5))==0
        else:assert z==-4*J*n**3*(r+1)**2*(2*r+1)/15
def main():
    a,F=build()
    signcheck(a,F)
    large(a,F)
    bounded(a,F)
    print("EXACT_C43_POLES_PASS")
if __name__=='__main__':main()
