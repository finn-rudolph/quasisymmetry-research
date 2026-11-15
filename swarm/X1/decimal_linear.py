"""Complete-pivot elimination for high-precision underdetermined Newton steps."""
from decimal import Decimal, getcontext
import numpy as np


def solve(A,b,return_pivots=False,threshold=None,diagnostics=None):
    A=A.copy(); b=b.copy();m,n=A.shape;order=np.arange(n);rank=0
    if threshold is None:threshold=Decimal(10)**(-(getcontext().prec-30))
    pivot_exponents=[]
    for k in range(min(m,n)):
        block=np.abs(A[k:,k:]);flat=int(np.argmax(block));i=k+flat//(n-k);j=k+flat%(n-k)
        if abs(A[i,j])<threshold:break
        A[[k,i]]=A[[i,k]];b[[k,i]]=b[[i,k]];A[:,[k,j]]=A[:,[j,k]];order[[k,j]]=order[[j,k]]
        v=A[k,k];pivot_exponents.append(abs(v).adjusted());A[k,k:]=A[k,k:]/v;b[k]=b[k]/v
        fac=A[k+1:,k].copy()
        A[k+1:,k:]-=fac[:,None]*A[k,k:];b[k+1:]-=fac*b[k]
        rank+=1
    y=np.full(n,Decimal(0),dtype=object)
    for i in range(rank-1,-1,-1):y[i]=b[i]-sum(A[i,j]*y[j] for j in range(i+1,n))
    x=np.full(n,Decimal(0),dtype=object);x[order]=y
    if diagnostics is not None:diagnostics.update(pivot_exponents=pivot_exponents)
    return (x,rank,order[:rank]) if return_pivots else (x,rank)
