"""Explicit finite-field Bezout certificates for D2 projection boundaries."""
import json,gzip,pathlib,math,functools,time
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq,nmod_poly
b=pathlib.Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(['x','y'],ordering='lex');x,y=C.gens();tags=['012','013','014','023','pair012_013'];Fs=[fmpq_mpoly(json.load(gzip.open(b/('cert_exception2_clean_'+s+'.json.gz'),'rt'))['resultant'],C) for s in tags];prime=32003;B=22257*x**3-60112*x**2+64864*x+17664;Bmod=nmod_poly([17664,64864,-60112,22257],prime);assert Bmod.factor()[1]==[(Bmod*pow(22257,-1,prime),1)]
def cmod(c):return int(c.numerator)%prime*pow(int(c.denominator)%prime,-1,prime)%prime
def trim(a):
 while a and not a[-1]:a.pop()
 return a
zero=nmod_poly([],prime);one=nmod_poly([1],prime)
def plus(a,b):return trim([(a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero) for i in range(max(len(a),len(b)))])
def neg(a):return [-v for v in a]
def times(a,b):
 z=[zero]*(len(a)+len(b)-1)
 for i,c in enumerate(a):
  for j,d in enumerate(b):z[i+j]=(z[i+j]+c*d)%Bmod
 return trim(z)
def divide(a,b):
 r=a[:];q=[zero]*max(0,len(a)-len(b)+1);g,inv,_=b[-1].xgcd(Bmod);assert g==1
 while r and len(r)>=len(b):
  k=len(r)-len(b);c=(r[-1]*inv)%Bmod;q[k]=c
  for j,d in enumerate(b):r[j+k]=(r[j+k]-c*d)%Bmod
  trim(r)
 return trim(q),r
def bezout(a,b):
 aa,bb=a[:],b[:];u,v=[one],[];r,s=[],[one]
 while bb:
  q,z=divide(aa,bb);aa,bb=bb,z;u,r=r,plus(u,neg(times(q,r)));v,s=s,plus(v,neg(times(q,s)))
 assert len(aa)==1;g,inv,_=aa[0].xgcd(Bmod);assert g==1;u=times(u,[inv]);v=times(v,[inv]);assert plus(times(u,a),times(v,b))==[one];return u,v
def encode(a):return [list(map(int,v.coeffs())) for v in a]
def coeff(f,k):return C.from_dict({(int(m[0]),0):c for m,c in zip(f.monoms(),f.coeffs()) if m[1]==k})
out={'prime':prime,'cubic':str(B),'cubic_mod_irreducible':True,'tags':tags};residues=[]
for f in Fs:
 _,r=divmod(f,B);k=min(int(m[1]) for m in r.monoms());assert k>=1;r=r//y**k;degree=int(r.degrees()[1]);cs=[]
 for j in range(degree+1):
  z=coeff(r,j);vals=[0]*3
  for m,c in zip(z.monoms(),z.coeffs()):assert m[0]<3;vals[int(m[0])]=cmod(c)
  cs.append(nmod_poly(vals,prime))
 assert cs[-1];residues.append((r,k,cs));print('CUBIC_RESIDUE',tags[len(residues)-1],'degree',degree,'removed_y',k,flush=True)
for j in range(1,len(residues)):
 try:u,v=bezout(residues[0][2],residues[j][2])
 except AssertionError:continue
 out['cubic_boundary']={'tags':[tags[0],tags[j]],'remainders':[str(residues[i][0]) for i in [0,j]],'removed_y':[residues[i][1] for i in [0,j]],'mod_polynomials':[encode(residues[i][2]) for i in [0,j]],'mod_bezout':[encode(u),encode(v)]};print('CUBIC_BEZOUT_PASS',tags[0],tags[j],flush=True);break
assert 'cubic_boundary' in out
specs=[]
for f in Fs:
 terms={}
 for m,c in zip(f.monoms(),f.coeffs()):k=int(m[1]);terms[k]=terms.get(k,0)+c*fmpq(8,3)**int(m[0])
 terms={k:c for k,c in terms.items() if c};val=min(terms);terms={k-val:c for k,c in terms.items()};den=math.lcm(*(int(c.denominator) for c in terms.values()));content=math.gcd(*(abs(int(c*den)) for c in terms.values()));cs=[0]*(max(terms)+1)
 for k,c in terms.items():cs[k]=int(c*den)//content
 poly=nmod_poly(cs,prime);assert poly.degree()==len(cs)-1;specs.append((cs,val,poly))
for j in range(1,len(specs)):
 g,u,v=specs[0][2].xgcd(specs[j][2])
 if g!=1:continue
 assert u*specs[0][2]+v*specs[j][2]==1;out['linear_boundary']={'tags':[tags[0],tags[j]],'specialized_quotients':[specs[i][0] for i in [0,j]],'removed_y':[specs[i][1] for i in [0,j]],'mod_bezout':[list(map(int,t.coeffs())) for t in [u,v]]};print('LINEAR_BEZOUT_PASS',tags[0],tags[j],flush=True);break
assert 'linear_boundary' in out
# The first polynomial has no constant or linear terms at (8/3,0).
assert coeff(Fs[0],0)%(3*x-8)**2==0 and coeff(Fs[0],1)%(3*x-8)==0
# For R1,R2,R4 both specialized polynomials contain y^2. For R3, G023 has a simple y root.
assert all(specs[i][1]>=2 for i in [0,1,2,4]) and specs[3][1]==1
out['squared_linear_factor_reason']={'first_vanishes_to_order2':True,'specialized_y_valuations':[v[1] for v in specs],'simple_root_tag':'023'}
out['verified']=True;blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000;(b/'cert_exception2_boundary_certificate.json.gz').write_bytes(blob);print('VERIFIED',flush=True)
