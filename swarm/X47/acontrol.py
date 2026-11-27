# Last updated 2026-11-27 00:34 by X47
"""Pointwise internal check of the full plane circuit via direct evaluation of the right cofactors."""
import json,pickle,sys
from pathlib import Path
from flint import nmod_mat
from aleftq import cl
src,fold=sys.argv[1:3]
folder=Path(fold)
st=json.loads((folder/'struct.json').read_text())
S,line=cl.load_system(str(folder/'system.json'))
sp=json.loads((folder/'support.json').read_text())
L=cl.Linear(line,sp['support'],st['order'],cl.load_rhs(S))
p=int(sys.argv[3]) if len(sys.argv)>3 else 65519
h=5;s=191
forms=[]
for poly in pickle.loads(Path(src).read_bytes())['polys']:
    f={}
    for m,(n,d) in poly.items():
        x,z,w,i,j,g=map(int,m);e=(x,z,w,g)
        f[e]=(f.get(e,0)+int(n)*pow(int(d),-1,p)*pow(h,i,p)*pow(s,j,p))%p
    forms.append(f)
rows=len(L.rows);cols=st['pivots'];pr=st['pivot_rows']
M=nmod_mat(rows,len(cols),p);T=nmod_mat(len(pr),len(cols),p)
ip={r:i for i,r in enumerate(pr)}
for j,k in enumerate(cols):
    i,mu=L.cols[k]
    for e,v in forms[i].items():
        m=tuple(a+b for a,b in zip(e,mu));r=L.rowidx[m]
        M[r,j]=v
        if r in ip:T[ip[r],j]=v
rhs=nmod_mat(rows,1,p);rhs[L.one,0]=1
b=nmod_mat(len(pr),1,p);b[ip[L.one],0]=1
coeff=T.solve(b)
assert M*coeff==rhs
print('direct right cofactor solve at h,s,p',h,s,p,'pivot determinant',T.det(),'verified',rows,'polynomial coefficients',flush=True)
coeff[0,0]+=1
assert M*coeff!=rhs
print('one altered cofactor rejected',flush=True)
