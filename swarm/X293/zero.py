"""Small curvature in the X chart."""
import sys
sys.path.insert(0,"swarm/X153")
from compact import *
import sympy as sp
q=Chart()
g=q.g
b,z,s=g['b'],g['z'],g['s']
F=q.field
B=dict(b=b+2*z,s=s+4*z)
H={**F,'b':F['b']-2*F['z'],'s':F['s']-4*F['z']}
H['R']=q.R
N='u v a b s c y'.split()
wt={j:1 for j in N}
for j,f in H.items():
    f=q.map(f,**B)
    H[j]=q.cut(f,2,wt)
    print(j,q.cut(f,1,wt))
def run(H,N,r):
    D={j:f for j,f in H.items() if j!='R'}
    R=H["R"]
    L=[]
    for i in range(8):
        L.append([sp.sympify(str(q.cut(R.derivative(q.idx[j]),0,wt).subs(dict(z=r,m=0))).replace('^','**')) for j in N])
        R=q.cut(q.D(R,D),1,wt)
    print(sp.Matrix(L))
    print(sp.Matrix(L).rref())
run(H,N,1)
