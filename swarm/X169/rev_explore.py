"""Numerical exploration of 1+3 test without the cubic match."""
import numpy as np
from reverse import particular,D
from scipy.linalg import expm
from math import pi,sqrt,atan
def crossing(i,n,l):
    w=sqrt(i*(i+2)*l-i*i-l*l/4)
    return (n*pi-atan(w/(i-l/2)))/w
def score(i,j,l):
    a,b=crossing(1,i,l),crossing(3,j,l)
    P=particular(l)
    m=np.array([[-8.,1.],[-48.,8.-l]])
    def val(t):
        y=expm(t*D(1,l))[:,1]
        z=expm(t*D(3,l))[:,1]
        H=expm(t*m)[1,:]
        E=H@np.array([1.,12.])
        return (np.exp(-2*t)*P[1]@np.kron(y,z)-H@P[:,3])/E
    # endpoint differences are exponentially small. Instead decompose into stable
    # and unstable exactly, dropping the unstable term in this particular ratio.
    a0=-l/2+np.sqrt(16-8*l+l*l/4)
    c0=-l-a0
    def w(t):
        y=expm(t*D(1,l))[:,1]
        z=expm(t*D(3,l))[:,1]
        v=np.array([1.,12.])
        u=P[:,3]
        left=np.array([-48.,8-l-c0])
        v0=v*(left@u)/(left@v)-u
        E=(expm(t*(m-a0*np.eye(2)))@v)[1]
        return (np.exp(-2*t)*P[1]@np.kron(y,z)+np.exp(c0*t)*v0[1])/E
    diff=w(b)*np.exp(-a0*(b-a))-w(a)
    return b-a,diff*np.exp((2+l)*a)
for i in range(1,7):
    for j in range(1,3):
        L=np.linspace(.607,.63,200)
        t=np.array([score(i,j,l) for l in L])
        signs=t[:,1]
        pos=t[:,0]>0
        ids=np.where(pos[:-1]&pos[1:]&(signs[1:]*signs[:-1]<0))[0]
        if np.any(pos): print(i,j,np.sum(pos),np.min(signs[pos]),np.max(signs[pos]),[(L[b],t[b,0]) for b in ids])

