import cvxpy as cp
import numpy as np
P=cp.Variable((2,2),symmetric=True)
R=np.diag([1.,0.])
Q=np.array([[0.,2.5],[2.5,1.]])
conditions=[P+Q>>0]
for l in (.34,.63):
    D=np.array([[-1.,-l],[2.,1-l]])
    conditions.append((3.8-l)*P-D.T@P-P@D>>4.5*R)
problem=cp.Problem(cp.Minimize(P[0,0]),conditions)
problem.solve(solver="CLARABEL")
print(problem.status,problem.value,P.value)
