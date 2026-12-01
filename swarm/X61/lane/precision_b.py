"""High-precision correction and independent checks for the asymmetric B 1/4-turn return.
Intrinsic closure and both screw conditions are fitted. K is entirely withheld.
"""
import argparse,json,os,time
from concurrent.futures import ProcessPoolExecutor
from decimal import Decimal as D,getcontext
import mpmath as mp
from precision import series,phat

START=['-.25323246126309373','.9206128797856262','-.9755233378072967',
       '-.7969007320856656','-.7501954665854713','-1.1785896548892456','10.2260714996486']
def integrate(P,n,order,nkeep=4):
    x,y,S,A,g,c,T=map(D,P)
    w=4*(1-x*x-y*y);p=(D(0),g,c)
    Y=[w.sqrt(),D(0),x,y,S,A]+list(map(D,[1,0,0,0,1,0,0,0,1,0,0,0]))
    sample=[Y];dt=T/n
    for i in range(n):
        Y=[sum(coeff) for coeff in series(Y,p,dt,order)]
        if (i+1)*nkeep%n==0:sample.append(Y)
    return sample,p
def residual(sample):
    Y=sample[-1];F=sample[0]
    # Rows T,N,B store the columns of Q. At angle pi/2, trace(Q)=1.
    axis=[(Y[11]-Y[13])/2,(Y[12]-Y[8])/2,(Y[7]-Y[9])/2]
    return [Y[j]-F[j] for j in range(1,6)]+[(Y[6]+Y[10]+Y[14]-1)/2,
                 sum(Y[15+j]*axis[j] for j in range(3))]
def task(arg):
    P,n,order,cpu=arg
    if cpu is not None:os.sched_setaffinity(0,{cpu})
    getcontext().prec=70
    return list(map(str,residual(integrate(P,n,order)[0])))
def K(Y,p):
    k,m,x,y,S,A=Y[:6];_,g,c=p;w=k*k;u=1/w;R=x*x+y*y;b=(S-w*y/2)/R;E=R+w/4
    H=2*E*E-b*S
    return -2*u*u*(x*H+(b*R+E*y)*A/R)-m*(c-g*(m*m+u*u)/2)-2*c*m
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bench',action='store_true');a=ap.parse_args()
    getcontext().prec=70;mp.mp.dps=66
    if a.bench:
        for n,o in [(128,32),(192,36),(256,40)]:
            t=time.monotonic()
            sample,p=integrate(START,n,o)
            print(n,o,round(time.monotonic()-t,3),mp.nstr(mp.mpf(str(max(map(abs,residual(sample))))),10),
                  mp.nstr(mp.mpf(str(K(sample[1],p))),25),flush=True)
        return
    P=mp.matrix(START);cpu=list(sorted(os.sched_getaffinity(0)))
    history=[]
    def params(V):return [mp.nstr(z,66) for z in V]
    inverse=None
    with ProcessPoolExecutor(max_workers=min(len(cpu),8)) as pool:
        for j in range(9):
            n,order=(224,48) if j==0 else (320,58)
            if j in (0,2):
                eps=mp.mpf('1e-21')
                rows=[params(P)]
                for k in range(7):
                    U=P.copy();U[k]+=eps;rows.append(params(U))
                vals=[mp.matrix(q) for q in pool.map(task,[(V,n,order,cpu[k%len(cpu)]) for k,V in enumerate(rows)])]
                rr=vals[0];J=mp.matrix(7)
                for k in range(7):J[:,k]=(vals[k+1]-rr)/eps
                inverse=J**-1
            else:
                sample,p=integrate(params(P),n,order)
                rr=mp.matrix(list(map(str,residual(sample))))
            history.append(mp.nstr(max(map(abs,rr)),7))
            if max(map(abs,rr))<mp.mpf('1e-41'):break
            P-=inverse*rr
    sample,p=integrate(params(P),448,62,nkeep=64)
    res=residual(sample);ks=[K(Y,p) for Y in sample];who=[0,8,16,24,32,40,48,56,64]
    # Periodic trapezoidal diagnostic for the centroid; this quantity was not fitted.
    YY=sample[:-1];ws=[Y[0]**2 for Y in YY]
    bar=sum(q*Y[1] for q,Y in zip(ws,YY))/sum(ws)
    Q=mp.matrix(3);Y=sample[-1]
    for k in range(3):
        for j in range(3):Q[j,k]=mp.mpf(str(Y[6+3*k+j]))
    shift=mp.matrix(list(map(str,Y[15:18])));gap=(mp.eye(3)+Q+Q**2+Q**3)*shift
    report=dict(digits=70,steps=448,order=62,history=history,
          P=[mp.nstr(z,56) for z in P],residual=[f'{z:.9E}' for z in res],
          four_period_gap=mp.nstr(mp.norm(gap),10),four_period_frame=mp.nstr(mp.norm(Q**4-mp.eye(3)),10),
          K_eighths=[f'{ks[i]:.41f}' for i in who],K_sample_range=f'{max(ks)-min(ks):.18f}',
          centered_d_64=f'{p[1]*bar:.16f}',
          max_im_P_eighths=mp.nstr(max(abs(phat(sample[i],p).imag) for i in who),10),
          E_error=f'{max(abs(Y[2]**2+Y[3]**2+Y[0]**2/4-1) for Y in sample):.9E}')
    print(json.dumps(report,indent=2))
if __name__=='__main__':main()
