"""Exploratory SDP for the cubic energy test."""
import cvxpy as cp
import numpy as np
import sys
deg=int(sys.argv[1]) if len(sys.argv)>1 else 5
grid=[(1.5,.57,0),(2.5,.606,-.15)]
def symm(v):return cp.bmat([[v[0],v[1]],[v[1],v[2]]])
M=cp.Variable((deg*len(grid)+1,3))
P=[symm(M[i]) for i in range(M.shape[0])]
E=np.array([[2,.7],[.7,.6]])
Q=np.array([[0.,2.5],[2.5,1.]])
z=cp.Variable()
conditions=[-P[0]>>1e-6*np.eye(2),P[-1]>>(.80+z)*E,
            P[-1]>>(.80+z)*E+Q/1.4]
for j,(L,l,m) in enumerate(grid):
    for i in range(deg+1):
        a=j*deg+i
        d=((deg-i)*(P[min(a+1,len(P)-1)]-P[a])+i*(P[a]-P[max(a-1,0)]))/L
        for lam in (l,.63):
            D=np.array([[-1.,-lam],[2.,1-lam]])
            for mu in (-.2,m):
                conditions.append((.6+.9*mu)*np.diag([1.,0])-d-P[a]@D-D.T@P[a]-mu*P[a]>>1e-6*np.eye(2))
problem=cp.Problem(cp.Maximize(z),conditions)
problem.solve(solver="CLARABEL")
print('status',problem.status,'final excess',z.value)
if M.value is None:raise ValueError('no SDP answer')
for row in M.value:print(" ".join("%.10f"%x for x in row))
