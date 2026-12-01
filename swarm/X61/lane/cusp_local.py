"""Fit further Taylor coefficients of the real law at a dynamically regularized B cusp."""
import argparse,ctypes,json
import numpy as np
from scipy.optimize import least_squares
from cusp_b import lib
from shooting import dbl

lib.cuspmoment.argtypes=[ctypes.c_double]*4+[dbl]
def phi(h,sgn):
    return sgn*np.sqrt(6)*h*h/((1+h*h)*np.sqrt(1+4*h*h))
def coefficients(h,P,d,g):
    K=np.empty(16);lib.cuspmoment(h,P,d,g,K);return K
def main():
    ap=argparse.ArgumentParser();ap.add_argument('shard',type=int);ap.add_argument('shards',type=int)
    a=ap.parse_args();rng=np.random.default_rng(458091);rows=[]
    for i in range(360):
        h=np.exp(rng.uniform(np.log(.15),np.log(5.5)))*rng.choice([-1,1])
        Psgn=rng.choice([-1,1]);d,g=rng.uniform(-45,45,2)
        pure=(i%4==0);extra=(i%2==1)
        if i%a.shards!=a.shard:continue
        sign=np.sign(h);v0=np.array([np.log(abs(h)),d,g]);ids=[0,1] if pure else [0,1,2]
        orders=np.arange(2,2+len(ids)+int(extra))
        def data(v):
            x=v0.copy();x[ids]=v;x[2]=0 if pure else x[2]
            H=sign*np.exp(x[0]);P=phi(H,Psgn)
            return [H,P,*x[1:]]
        def fun(v):
            return coefficients(*data(v))[orders]*(.5**orders)
        lo=np.array([np.log(.09),-150.,-150.]);hi=np.array([np.log(8.),150.,150.])
        r=least_squares(fun,v0[ids],bounds=(lo[ids],hi[ids]),x_scale='jac',max_nfev=180,
                        ftol=1e-13,xtol=1e-13,gtol=1e-13)
        params=data(r.x);K=coefficients(*params)
        rows.append(dict(i=i,pure=pure,extra=extra,orders=orders.tolist(),v=params,start=data(v0[ids]),
                         cost=np.linalg.norm(r.fun),fitted=max(abs(K[orders])),rest=max(abs(K[1:9])),
                         next=K[orders[-1]+1],coeff=K[:9].tolist()))
    with open(f'runs/cusplocal_{a.shard}.jsonl','w') as f:
        for row in rows:f.write(json.dumps(row)+'\n')
if __name__=='__main__':main()
