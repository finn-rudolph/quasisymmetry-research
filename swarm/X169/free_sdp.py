"""Search quadratic tests with unrestricted lower endpoint (float64)."""
import cvxpy as cp
import numpy as np
from itertools import product
def solve(p,gamma):
    C=p*(p+2)
    B=C*C-4*p*p
    z0=1/(C+2*p)
    zr,zl=np.roots([B,gamma-2*C,1])
    I=np.eye(2)
    t=cp.Variable()
    cond=[]
    sy=lambda:cp.Variable((2,2),symmetric=True)
    rows=[(sy(),sy()) for i in range(2)]
    for i,(K,M) in enumerate(rows):
        cond.append(M[0,0]==0)
        for l,z in product((0,gamma),[(z0,zl+1.e-9),(zr-1.e-9,None)][i]):
            D=np.array([[-p,-l],[C-p,p-l]])
            Q=[None,np.array([[12/5,9*l/10],[9*l/10,0]]),
               np.array([[93,(53*l+12)/2],[(53*l+12)/2,2*l]])/120][p]
            A=(C-2)*K+K@D+D.T@K+M
            G=-B*K+(l-C-2)*M+M@D+D.T@M
            cond.append((-G if z is None else Q-A-z*G)>>t*I)
    cond.append(rows[0][0][0,0]-rows[1][0][0,0]>=t)
    prob=cp.Problem(cp.Maximize(t),cond)
    prob.solve(solver="CLARABEL")
    print(p,gamma,z0,zl,zr,prob.status,prob.value)
    if t.value is not None and t.value>0:
        for row in rows:
            print(' '.join('%.12f'%v for H in row for v in H.value[np.triu_indices(2)]))
if __name__=='__main__':
    for p in (1,2):
        for gamma in (.63,.60613,.57,.55,.51,.5081,.50):
            solve(p,gamma)
