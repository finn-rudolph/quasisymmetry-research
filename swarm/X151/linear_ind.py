"""Indicial pencil at linear speeds and at the fast pole."""
from top_inf import load,env0,Y,t,d,n,sy,coeff
from pole7 import wg,group,top,rat,fac
from at8 import kill_pi
from itertools import combinations
R=sy.Symbol("R")
def subs(Y,t,fast=False):
    a,b,c=sy.symbols("a b c")
    x=0 if fast else Y
    env=dict(x=x,nu=n,ni=1/n,k=1,ki=1)
    der=dict(x=a)
    P=Y+x
    T=t
    A=a+b
    C=c
    for j in range(9):
        env["P"+str(j)]=P
        env["T"+str(j)]=T
        der["P"+str(j)]=A
        der["T"+str(j)]=C
        A=Y*(j+1-R)*A+b*(j+1)*P
        C=Y*(j+1-R)*C+b*(j+1)*T
        P*=Y*(j+1)
        T*=Y*(j+1)
    return env,der
def matrix(r,F,fast=False,t0=0,show=1):
    a,b,c=sy.symbols("a b c")
    env,der=subs(Y,t0,fast)
    env.update(env0(r))
    x=0 if fast else Y
    p=[a*((1-R)*Y-2*x)+b*x]
    for tag,f in F.items():
        if tag=="H":continue
        if not fast:f=kill_pi(r,f)
        z=group(r,f,**wg(1,1))
        y=z[max(z)]
        val=sy.expand(sum(der[j]*coeff(r,y.derivative(r.idx[j]),env) for j in der if y.degrees()[r.idx[j]]>0))
        p.append(val)
    d0=d if fast else 8+20*(4*Y**2+t0**2)
    mat=sy.Matrix(p).jacobian([a,b,c]).subs(d,d0)
    return mat
def main(j=2):
    r,F=load(j)
    for fast in (False,True):
        mat=matrix(r,F,fast)
        yvals=[-rat(1,4)] if fast else [-rat(1,9),rat(5,583)]
        print("general",fast,flush=True)
        for row in mat.tolist()[:3]:
            print([sy.factor(v) for v in row],flush=True)
        for h in yvals:
            def sub(v):return sy.factor(sy.rem(v,Y*Y-h,Y))
            M=mat.applyfunc(sub)
            print("case",h,flush=True)
            for i in range(M.rows):print(i,M[i,:],flush=True)
            minors=[]
            for i in combinations(range(M.rows),3):
                D=sub(M[list(i),:].det())
                if D:minor=sy.factor(D);minors.append(D)
                if i==(0,1,2):print("main",D,flush=True)
            print("gcd",sy.factor(sy.gcd_list(minors)),flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
