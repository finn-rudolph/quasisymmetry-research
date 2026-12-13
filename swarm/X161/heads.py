"""Slow curvature poles, extracting symbolic leading systems."""
import sys,traceback
sys.path.insert(0,'swarm/X152')
from full import build,group,delta
import sympy as s
from functools import lru_cache
x,p,h,z,g,n,Y=s.symbols('x p h z g n Y')
i=s.I
u,v,w=s.symbols('u v w')
B,E,d,b,C,F,W,C12=s.symbols('B E d b C F W C12')
P=[p,u,v,w]+list(s.symbols('p4:10'))
H=[h]+list(s.symbols('h1:10'))

def dot(f,D):return s.expand(sum(s.diff(f,a)*b for a,b in D.items()))
def jets(T,ord=6):
    D={H[j]:H[j+1] for j in range(ord)}
    L=[s.Integer(1)]
    for j in range(ord):L.append(s.expand(h*L[-1]+dot(L[-1],D)))
    env={s0+str(a):((i*n)**(1+a)*P[a] if s0=='P' else (i*n)**a*T*L[a])
         for s0 in 'PT' for a in range(ord+1)}
    # B now stands for i*b11, C=c30-c12, F=i*c21.
    env.update(k=1,L=1,n=n,h=1/n,X=i*n*x,b11=-i*B,b20=b,b02=b+E,
               pp=2+2*E-2*b-d,c30=C+C12,c12=C12,c21=-i*F,I2=W/n)
    return env
def convert(r,f,env):
    return s.expand(sum(s.Rational(str(c))*s.prod(env[a]**int(j) for a,j in zip(r.names,m) if j) for m,c in f.to_dict().items()))
def head(r,F,wt,caps,env):
    out={}
    for key,cap in caps.items():
        part=group(r,F[key],wt)
        assert max(part)==cap,(key,max(part),cap)
        out[key]=convert(r,part[cap],env)
    return out
def norm(r,F,beta):
    wt=dict(k=2,L=-2)
    wt.update({'T'+str(a):beta for a in range(10)})
    caps=dict(Q=4,C=4+beta,M=4,N=8) if beta<=2 else dict(Q=2*beta,C=3*beta,M=4*beta-4,N=4*beta)
    ans=head(r,F,wt,caps,jets(Y))
    divs=dict(Q=(i*n)**2,C=(i*n)**2*Y,M=(i*n)**2,N=(i*n)**3)
    for k,f in ans.items():
        y=s.cancel(f/divs[k]).expand()
        if beta>2:
            y=s.cancel(y/Y**(2 if k in 'QC' else 4)).expand().subs(Y,-n*z)
        else:
            y=s.expand(y).subs(Y**2,g)
        assert not y.has(Y) and not y.has(n),(k,y)
        ans[k]=s.expand(y)
    return ans

def solve(eq,var):
    a=eq.diff(var)
    assert a and not a.has(var)
    return s.cancel(var-eq/a)

def go():
    r,F=build()
    for beta in (4,3,2,1):
        f=norm(r,F,beta)
        print('beta',beta)
        for k,a in f.items():print(k,a)
        if beta==4:
            da=solve(f['Q'],H[1])
            C0=f['C'].subs(H[1],da)
            dp=solve(f['M'].subs(H[1],da),u)
            D={x:x*x-1+2*z,h:da,p:dp,z:(h-2*p+2*x)*z}
            N0=f['N'].subs({H[2]:dot(da,D),v:dot(dp,D),H[1]:da,u:dp})
            print('C0',s.factor(C0),'dp',dp,'N',s.factor(N0))
            print('DC0',s.factor(dot(C0,D)))
        if beta==2:
            dp=solve(f['Q'],u)
            C0=f['C'].subs(u,dp)
            print('C0',s.factor(C0),'dp',dp)
            print('M after dp',s.factor(f['M'].subs(u,dp)))
if __name__=='__main__':
    try:go()
    except Exception:traceback.print_exc();raise SystemExit(3)
