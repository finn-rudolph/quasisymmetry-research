"""Independent high-precision check of a rejected 1/4-turn shooting orbit.
Decimal Taylor arithmetic for the IVP and mpmath for the printed polynomial
and Newton correction. The withheld midpoint is never used in correction.
"""
from decimal import Decimal as D,getcontext
import json
from pathlib import Path
import sys
import time
import mpmath as mp
import numpy as np
from closure import half,closure_tests
from shooting import defects

STREAM=compile(Path('degenerate_axis.md').read_text().split('Phat = ')[1].split('```')[0].strip(),
               'degenerate_axis.md','eval')
def conv(a,b,k):
    return sum(x*y for x,y in zip(a[:k+1],b[k::-1]))
def quo(num,b,q,k):
    if k:num-=sum(x*y for x,y in zip(b[1:k+1],q[::-1]))
    return num/b[0]

def series(Y,p,dt,n):
    # State begins with kappa, m, x, y, S, A. Remaining entries are Frenet and position.
    k,m,x,y,S,A,*frame=[[z] for z in Y]
    a,g,c=p
    w=[];u=[];xx=[];yy=[];R=[];rot=[];lam=[];dy2=[];source=[]
    for j in range(n):
        w.append(conv(k,k,j)); u.append(quo(D(j==0),w,u,j))
        xx.append(conv(x,x,j));yy.append(conv(y,y,j));R.append(xx[j]+yy[j])
        rot.append(quo(S[j]-conv(w,y,j)/2,R,[rot[i]+2*y[i] for i in range(j)],j)-2*y[j])
        lam.append(quo(a*conv(w,m,j)/2,R,lam,j))
        dx=conv(lam,x,j)-conv(rot,y,j)-w[j]/4
        dy=conv(lam,y,j)+conv(rot,x,j)
        dy2.append(dy+2*conv(x,y,j))
        q=conv(m,m,j)+conv(u,u,j)
        source.append((c if j==0 else 0)-g*q/2+3*a*conv(m,dy2,j))
        dA=conv(w,source,j)-a*(3*dx+(xx[j]-11*yy[j])/2)
        fac=dt/(j+1)
        dk=conv(k,x,j);dm=2*conv(u,y,j)
        for i in range(len(frame)//4):
            T,N,B,G=frame[i],frame[i+3],frame[i+6],frame[i+9]
            tq=conv(k,N,j);nq=-conv(k,T,j)+conv(y,B,j)
            bq=-conv(y,N,j)
            G.append(fac*T[j]);T.append(fac*tq);N.append(fac*nq);B.append(fac*bq)
        k.append(fac*dk);m.append(fac*dm);x.append(fac*dx);y.append(fac*dy)
        S.append(fac*A[j]);A.append(fac*dA)
    return [k,m,x,y,S,A,*frame]

def phat(Y,p):
    jet=series(Y[:6],p,D(1),4)
    convmp=lambda d:mp.mpf(str(d))
    a,g,c=map(convmp,p);w=convmp(Y[0])**2
    loc=dict(u=1/w,m=convmp(Y[1]),aF=a,dFG=0,dGG=g,aG=0,eta=0,aFF=0,aFFF=0,I=mp.j)
    for j in range(5):
        P=mp.factorial(j)*(convmp(jet[2][j])+mp.j*convmp(jet[3][j]))
        loc['p'+str(j)]=P;loc['q'+str(j)]=P.conjugate()
    return eval(STREAM,{'__builtins__':{}},loc)

def sample(P,steps,order,nkeep=2):
    y,h,S,g,c,a=(D(str(z)) for z in P)
    Y=[D(1),D(0),D(0),y,S,D(0)]+list(map(D,[1,0,0,0,1,0,0,0,1,0,0,0]))
    out=[Y];dt=h/steps
    for j in range(steps):
        Y=[sum(terms) for terms in series(Y,(a,g,c),dt,order)]
        if nkeep*(j+1)%steps==0:out.append(Y)
    return out,(a,g,c)
def eq(P,steps,order):
    out,p=sample(P,steps,order)
    Z=np.array([mp.mpf(str(d)) for d in out[-1]],dtype=object)
    val=[phat(st,p)/4 for st in out]
    triple=Z[15]*Z[11]-Z[17]*Z[9]
    resid=mp.matrix([Z[1],Z[2],Z[5],Z[10]+mp.sqrt(mp.mpf('.5')),triple,(val[-1]-val[0]).real])
    return resid,val
def double_eq(v):
    y,h,S,g,c,a=v
    z=np.array([1.,0.,0.,y,S,0.]);par=np.array([a,0.,g,c])
    Y=half(z,par,h,4096)
    dot,dr=closure_tests(Y)
    ob=defects(np.stack([z,Y[:6]]),par)[:,0]/4
    return np.r_[Y[[1,2,5]],dot+np.sqrt(.5),dr,ob[1]-ob[0]]
def precond(P):
    V=np.array(P,dtype=float)
    jac=np.empty((6,6))
    for j in range(6):
        t=np.zeros(6);t[j]=5e-7*max(.1,abs(V[j]))
        jac[:,j]=(double_eq(V+t)-double_eq(V-t))/(2*t[j])
    return mp.matrix(np.linalg.inv(jac).tolist())
START=['.3384086534644606',str(np.exp(1.2754467874770818)),'.05643019203678254',
       '.09674481769528216','.05812157041398333','-.0039258431919703815']
def main():
    mp.mp.dps=62;getcontext().prec=66
    P=mp.matrix(list(map(mp.mpf,START)))
    if 'bench' in sys.argv:
        for n,o in [(32,24),(64,28),(96,32)]:
            t=time.monotonic();r,v=eq(P,n,o)
            print(n,o,time.monotonic()-t,mp.nstr(mp.norm(r),8),mp.nstr(v[1].real,28),flush=True)
        return
    inverse=precond(P)
    for j in range(7):
        rr,V=eq(P,112,52)
        if max(abs(z) for z in rr)<mp.mpf('1e-43'):break
        P-=inverse*rr
    rr,V=eq(P,160,54)
    out=dict(order=54,steps=160,digits=getcontext().prec,
        P=[mp.nstr(z,54) for z in P],residual=[mp.nstr(z,12) for z in rr],
        real_P_over_4=[mp.nstr(z.real,53) for z in V],
        imag_P_over_4=[mp.nstr(z.imag,10) for z in V])
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
