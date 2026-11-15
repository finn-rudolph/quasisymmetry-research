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
rr,piv=M.rref(); print('rref done',time.time()-start,'rank',len(piv),flush=True)
rm=rr.to_Matrix();targets=[i for i,t in enumerate(cols) if t[1]+t[2]==0]
constraints=[]
for i in range(rm.rows):
 supp=[j for j in range(rm.cols) if rm[i,j]!=0]
 if supp and all(j in targets for j in supp):constraints.append({str(cols[j]):str(rm[i,j]) for j in supp})
print('targets',[(i,cols[i]) for i in targets],'constraints',constraints,flush=True)
Path('swarm/X25/runs').mkdir(exist_ok=True)
Path(f'swarm/X25/runs/nonzero_modes_D{N}_p{args.parity}.json').write_text(json.dumps({'degree':N,'parity':args.parity,'rows':rows,'columns':cols,'rank':len(piv),'constraints':constraints,'elapsed':time.time()-start},indent=2))
# Produce a characteristic-zero polynomial identity for each value row.
# Reduce [M | identity], then clear all rational-function denominators in
# the selected row. This retains exceptional parameter factors explicitly.
aug=DomainMatrix.hstack(M,DomainMatrix.eye(M.shape[0],K)); ar,apiv=aug.rref(); am=ar.to_Matrix()
certs=[]
for row in range(len(piv)):
 supp=[j for j in range(len(cols)) if am[row,j]!=0]
 if supp and all(j in targets for j in supp):
  vals=list(am[row,:]);den=sp.Poly(1,c,la,domain=sp.QQ)
  for val in vals:
   dd=sp.Poly(sp.fraction(sp.cancel(val))[1],c,la,domain=sp.QQ)
   den=sp.lcm(den,dd)
  cleared=[sp.cancel(den.as_expr()*v) for v in vals]
  g=None
  for val in cleared:
   if val!=0:g=sp.Poly(val,c,la) if g is None else sp.gcd(g,sp.Poly(val,c,la))
  if g is not None:cleared=[sp.cancel(v/g.as_expr()) for v in cleared]
  identity=[sp.factor(cleared[j]) for j in targets]
  print('CERT',identity,'time',time.time()-start,flush=True)
  # Independent direct multiplication in the original symbolic matrix.
  weights=cleared[len(cols):]
  for j in range(len(cols)):
   assert sp.expand(sum(weights[i]*mat[i][j] for i in range(len(mat)))-cleared[j])==0
  certs.append({'value_coefficients':{str(cols[j]):str(cleared[j]) for j in targets},'weights':[str(w) for w in weights]})
out=Path(f'swarm/X25/runs/nonzero_modes_D{N}_p{args.parity}.json');data=json.loads(out.read_text());data['certificates']=certs;data['elapsed']=time.time()-start;out.write_text(json.dumps(data,indent=2));print('certified',time.time()-start,flush=True)
