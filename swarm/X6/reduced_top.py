"""Small Cartesian top block over Q[direction 2-jet]. Python via swarm/sw run X6.
Uses a polynomial pseudo-lift; its divergence defect records first compatibility.
"""
import sys, pickle, time
from pathlib import Path
import sympy as s
x,y,z=s.symbols('x y z'); X=(x,y,z)
a,b,p,q,r,t=s.symbols('a b p q r t')
M=s.Matrix([[p,q],[r,t]]); av=s.Matrix([a,b]); xy=s.Matrix([x,y])
mons2=[x*x,x*y,y*y,x*z,y*z,z*z]
c=s.symbols('c0:6'); d=s.symbols('d0:6')
B1=s.Matrix([p*x+q*y+a*z,r*x+t*y+b*z,0])
B2=s.Matrix([sum(u*v for u,v in zip(c,mons2)),sum(u*v for u,v in zip(d,mons2)),0])
params=(a,b,p,q,r,t)+c+d

def exp(v): return v.applyfunc(s.expand) if isinstance(v,s.MatrixBase) else s.expand(v)
def E(v,B): return exp((v.jacobian(X)+v.jacobian(X).T)*B)
def div(v): return s.expand(sum(s.diff(v[i],X[i]) for i in range(3)))
def K(e,D=0): return s.expand(s.diff(s.diff(e[0],x)+s.diff(e[1],y),z)-s.diff(D-e[2]/2,z,2)-(s.diff(e[2],x,2)+s.diff(e[2],y,2))/2)
def lap(f): return s.expand(s.diff(f,x,2)+s.diff(f,y,2))
def lapinv(f):
    out=0; g=s.expand(f); j=0
    while g!=0:
        h=g
        for _ in range(2*j+2): h=s.integrate(h,x)
        out+=(-1)**j*h
        g=s.diff(g,y,2); j+=1
    out=s.expand(out); assert lap(out)==s.expand(f)
    return out

def modes(n):
    out=[]
    for k in range(n+2):
        ch=x**k*y**(n+1-k)
        out.append(s.Matrix([s.diff(ch,y),-s.diff(ch,x),0]))
    w=s.Poly((x+s.I*y)**n,x,y)
    for fn in (s.re,s.im):
        f=s.expand(sum(fn(v)*x**i*y**j for (i,j),v in w.terms()))
        out.append(s.Matrix([-z*s.diff(f,x),-z*s.diff(f,y),f]))
    return out

def lift(v):
    e=E(v,B1)
    assert e[2]==0
    v1=s.Matrix([-s.integrate(e[0],z),-s.integrate(e[1],z),0])
    # integration constants zero; repair the z-linear divergence term.
    f1=lapinv(s.diff(div(v1),z).subs(z,0))
    v1+=s.Matrix([-z*s.diff(f1,x),-z*s.diff(f1,y),f1])
    v1=exp(v1)
    assert E(v1,s.Matrix([0,0,1]))==-e
    assert s.expand(div(v1)+z*z*K(e)/2)==0
    return v1

def make(n):
    bs=modes(n); bs1=modes(n+1)
    uppermons=[x**k*y**(n-2-k) for k in range(n-1)]
    lowerexp=[(i,j,n-1-i-j) for i in range(n) for j in range(n-i)]
    lowermons=[x**i*y**j*z**k for i,j,k in lowerexp]
    def coeff(f,ms):
        po=s.Poly(s.expand(f),X)
        return [po.coeff_monomial(m) for m in ms]
    cols=[]
    for k,v in enumerate(bs):
        ra=K(E(v,B1)); assert s.diff(ra,z)==0
        v1=lift(v)
        h=K(E(v1,B1)+E(v,B2))
        cols.append(coeff(ra,uppermons)+coeff(h,lowermons))
    for v in bs1:
        ra=K(E(v,B1)); assert s.diff(ra,z)==0
        cols.append([0]*len(uppermons)+coeff(ra,lowermons))
    T=s.Matrix(cols).T
    return dict(N=n,T=T,params=params,lowerexp=lowerexp,uppermons=uppermons)

if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 6
    now=time.time(); obj=make(n)
    with open(f'swarm/X6/runs/top_N{n}.pkl','wb') as f: pickle.dump(obj,f)
    T=obj['T']; print('N',n,'shape',T.shape,'seconds',round(time.time()-now,2),flush=True)
    for label,sub in [('generic',{}),('crit',{a:0,b:0}),('sigma',{a:1,b:0,t:p,r:-q})]:
        U=T.subs(sub); vals={v:i+2 for i,v in enumerate(params) if v not in sub}
        num=U.subs(vals)
        print(label,'rank(sample Q)',num.rank(),'nullity',num.cols-num.rank(),flush=True)
    zrows={k:[n-1+i for i,m in enumerate(obj['lowerexp']) if m[2]==k] for k in range(n)}
    print('nonzero lower z powers',[k for k,rows in zrows.items() if any(T[i,j]!=0 for i in rows for j in range(T.cols))])
