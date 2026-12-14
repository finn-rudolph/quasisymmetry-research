"""Exploratory float64 SDP in backward time."""
import cvxpy as cp
import numpy as np
from itertools import product
import sys
from rev23 import solve, R
from reverse import D
g=.618
P,Q=[np.array(m,float) for m in solve(R(str(g)))]
def matrix(l,r,z):
    D3=np.array([[0,1],[9-15*l,-l]])
    A=np.zeros((4,4))
    A[:2,:2]=-D(2,l)-r*np.eye(2)
    A[2:,2:]=-D3+r*np.eye(2)
    blk=-(l-g)*(Q[0]-z*Q[1]).reshape(2,2)@np.array([[-3,1],[15,1]])/2
    F=np.zeros((4,4))
    F[:2,2:]=blk
    F[2:,:2]=blk.T
    return A,F
def cone(v,w):
    C=np.zeros((4,4))
    C[2:,2:]=np.array([[-v*w,(v+w)/2],[(v+w)/2,-1]])
    return C
EPS=1.e-5
cond=[]
mults=[]
def check(H,Hd,l0,l1,r,slope):
    for l,z in product([l0,l1],[1/16.25,.066]):
        A,F=matrix(l,r,z)
        K=F+Hd+H@A+A.T@H-(9.25-101.5625*z)*H
        if slope is not None:
            m=cp.Variable(nonneg=True)
            mults.append(m)
            K+=m*cone(slope,3)
        if l1<=.50:
            m=cp.Variable(nonneg=True)
            mults.append(m)
            C=np.zeros((4,4))
            C[:2,:2]=np.array([[-8.,-1.],[-1.,0.]])/10
            K+=m*C
        cond.append(-K>>EPS*np.eye(4))
def sy():
    return cp.Variable((4,4),symmetric=True)
N=int(sys.argv[1]) if len(sys.argv)>1 else 5
grid=[(1.2,.606),(1.2,.606),(1.5,.57)]
# last segment to 3.9
rows=[sy() for _ in range(N*len(grid)+1)]
for k,(width,minimum) in enumerate(grid):
    for i in range(N+1):
        n=k*N+i
        H=rows[n]
        Hd=((N-i)*(rows[min(n+1,len(rows)-1)]-H)+i*(H-rows[max(n-1,0)]))/width
        check(H,Hd,minimum,.63,0,None)
H=rows[-1]
for l0,l1,r0 in [(0,.3,1.95),(.3,.45,1.28),(.45,.50,1),(.50,.57,.4),(.57,.60,0),(.60,.606,-.3),(.606,.63,None)]:
    check(H,0,l0,l1,0,r0)
T=cp.Variable()
for v in [-.01,0,.01]:
    G=(v-1)/18
    X=np.array([1,0,G,1+3*G])
    cond.append(T>=X@rows[0]@X)
cond.append(rows[0][2:,2:]>>EPS*np.eye(2))
prob=cp.Problem(cp.Minimize(T),cond)
prob.solve(solver='CLARABEL')
print('status',prob.status,prob.value)
if T.value is None:raise ValueError('no solution')
for H in rows:
    print(' '.join('%.11g'%v for v in H.value[np.triu_indices(4)]))

print('mults', ' '.join('%.11g'%m.value for m in mults))
