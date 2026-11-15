"""Exact QQ(c,lambda) mode elimination; writes only X25/runs."""
import argparse,json,time
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix

ap=argparse.ArgumentParser();ap.add_argument('--degree',type=int,default=4);ap.add_argument('--parity',type=int,default=-1);args=ap.parse_args()
start=time.time();x,z,c,la=sp.symbols('x z c la');R=1+x;N=args.degree
psi=(R**2-1)**2+c*R**2*z**2;q=sp.diff(psi,x);r=sp.diff(psi,z)
# parity=-1 is the full system. Other values impose a restricted ansatz;
# parity is NOT a symmetry reduction at fixed lambda.
cols=[]
for k in range(3):
 for d in range(N+1):
  for j in range(d+1):
   i=d-j
   if args.parity == -1 or j%2==(args.parity if k<2 else 1-args.parity):cols.append((k,i,j))
cols.sort(key=lambda t:(-t[1]-t[2],t[0],-t[1]))
mons=[(i,j) for d in range(N) for j in range(d+1) for i in [d-j]]
rows=[(e,i,j) for e in range(4) for i,j in mons]
mat=[[0]*len(cols) for _ in rows];rid={t:i for i,t in enumerate(rows)}
for col,(k,i,j) in enumerate(cols):
 v=[0,0,0];v[k]=x**i*z**j;a,b,w=v
 T=R*sp.diff(b,x)-b+la*a;U=R*sp.diff(b,z)+la*w;d=sp.diff(a,z)+sp.diff(w,x)
 eq=[R*(sp.diff(a,x)+sp.diff(w,z))+a+la*b,
 2*R*r*sp.diff(a,x)+T-R*q*d,
 r*T+2*(a+la*b)-q*U,
 R*r*d+U-2*R*q*sp.diff(w,z)]
 for e,f in enumerate(eq):
  for (ii,jj),coef in sp.Poly(f,x,z).terms():
   if ii+jj<N:mat[rid[e,ii,jj]][col]=coef
nonzero=[i for i,row in enumerate(mat) if any(t!=0 for t in row)]
mat=[mat[i] for i in nonzero];rows=[rows[i] for i in nonzero]
print('built',N,args.parity,len(mat),len(cols),'time',time.time()-start,flush=True)
# Left-null certificates with high coefficients eliminated first, retaining a0 or w0 last.
K=sp.QQ.frac_field(c,la)
M=DomainMatrix.from_Matrix(sp.Matrix(mat)).convert_to(K)
print('converted',time.time()-start,flush=True)
valuecols=[j for j,t in enumerate(cols) if t[1]+t[2]==0]
highcols=[j for j in range(len(cols)) if j not in valuecols]
H=M.extract(list(range(len(mat))),highcols)
ns=H.transpose().nullspace().to_Matrix();print('nullspace',ns.shape,'time',time.time()-start,flush=True)
certs=[];normal=[]
for kk in range(ns.rows):
 vals=list(ns[kk,:]);den=sp.Poly(1,c,la,domain=sp.QQ)
 for val in vals:den=sp.lcm(den,sp.Poly(sp.fraction(sp.cancel(val))[1],c,la,domain=sp.QQ))
 weights=[sp.cancel(den.as_expr()*v) for v in vals];g=None
 for val in weights:
  if val!=0:g=sp.Poly(val,c,la) if g is None else sp.gcd(g,sp.Poly(val,c,la))
 weights=[sp.cancel(v/g.as_expr()) for v in weights]
 product=[sp.expand(sum(weights[i]*mat[i][j] for i in range(len(mat)))) for j in range(len(cols))]
 assert all(product[j]==0 for j in highcols)
 row=[sp.factor(product[j]) for j in valuecols];normal.append(row)
 print('NORMAL',kk,row,'time',time.time()-start,flush=True)
 certs.append({'weights':[str(t) for t in weights],'value_row':[str(t) for t in row]})
# The axis relation a+lambda*b=0 is exact. Substitute it to reduce3 values to b,w.
Nmat=sp.Matrix([[sp.expand(row[1]-la*row[0]),row[2]] for row in normal])
minors=[];g=None
for i in range(Nmat.rows):
 for j in range(i+1,Nmat.rows):
  p=sp.expand(Nmat.extract([i,j],[0,1]).det())
  if p!=0:
   pp=sp.Poly(p,c,la,domain=sp.QQ);g=pp if g is None else sp.gcd(g,pp)
   fact=sp.factor(p);print('MINOR',i,j,fact,flush=True);minors.append({'rows':[i,j],'polynomial':str(p),'factor':str(fact)})
print('GCD',sp.factor(g.as_expr()) if g is not None else None,flush=True)
Path('swarm/X25/runs').mkdir(exist_ok=True);Path(f'swarm/X25/runs/nonzero_normal_D{N}.json').write_text(json.dumps({'degree':N,'rows':rows,'columns':cols,'valuecols':valuecols,'certificates':certs,'reduced_normal':[[str(t) for t in row] for row in Nmat.tolist()],'minors':minors,'gcd':str(g.as_expr()) if g is not None else None,'elapsed':time.time()-start},indent=2));print('DONE',time.time()-start,flush=True)
