"""Independent exact replay of the X34 constant-direction reduction.

Reads the producer's recorded transformations but reconstructs each ideal
operation from the original input. No producer functions are imported.
"""
import argparse,json,math,hashlib,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
ap=argparse.ArgumentParser();ap.add_argument('reduced_model');args=ap.parse_args();start=time.time()
path=Path(args.reduced_model);d=json.loads(path.read_text());source=Path(d['affine_source']);old=json.loads(source.read_text());assert d['prime']==old['prime']==0
names=d['affine_source_variables'];assert names==old['variables'];C=fmpq_mpoly_ctx.get(names,ordering='lex');gens=C.gens();fs=[fmpq_mpoly(s,C) for s in old['equations']]
def integral_primitive(f):
 dd=f.to_dict();den=math.lcm(*(int(c.denominator) for c in dd.values()));ints={m:int(c*den) for m,c in dd.items()};content=math.gcd(*(abs(z) for z in ints.values()));assert content>0
 return C.from_dict({m:fmpq(z,content) for m,z in ints.items()})
def associate_key(f):
 assert f
 # Canonical projective coefficient tuple, independent of monomial order.
 dd=f.to_dict();lead=dd[max(dd)];return tuple((m,str(c/lead)) for m,c in sorted(dd.items()))
records=[]
for s,rec in enumerate(d['affine_steps']):
 v=[fmpq(t) for t in rec['direction']];k=rec['coordinate'];assert len(v)==len(names) and v[k]==1
 scope=rec.get('direction_scope',d.get('direction_scope','all'));assert scope in ('all','pivot')
 pivot=rec['pivot']
 if scope=='pivot':assert pivot is not None and 0<=pivot<len(fs)
 # The shear x_k=y_k, x_j=y_j+v_j*y_k has determinant one.
 images=[g+v[j]*gens[k] if j!=k else gens[k] for j,g in enumerate(gens)]
 new=[]
 for i,f in enumerate(fs):
  directional=sum((v[j]*f.derivative(j) for j in range(len(names))),C.constant(0))
  if scope=='all' or i==pivot:assert not directional or directional.total_degree()==0
  g=f.compose(*images);assert g.derivative(k)==directional.compose(*images);new.append(g)
 if pivot is None:
  assert all(not f.derivative(k) for f in new);fs=new
 else:
  assert 0<=pivot<len(new);e=new[pivot];c=fmpq(rec['coefficient']);assert c!=0 and e.derivative(k)==c
  rhs=fmpq_mpoly(rec['rhs'],C);assert not rhs.derivative(k);assert e==c*(gens[k]-rhs)
  images2=list(gens);images2[k]=rhs;assert e.compose(*images2)==0
  fs=[f.compose(*images2) for j,f in enumerate(new) if j!=pivot]
 fs=[integral_primitive(f) for f in fs if f]
 assert all(not f.derivative(k) for f in fs)
 records.append({'step':s,'direction_scope':scope,'coordinate':names[k],'pivot':pivot,'equations_after':len(fs)})
 print('EXACT_AFFINE_STEP_PASS',records[-1],flush=True)
actual=[fmpq_mpoly(s,C) for s in d['equations']];assert sorted(associate_key(f) for f in fs)==sorted(associate_key(f) for f in actual)
active=[j for j in range(len(names)) if any(f.degrees()[j]>0 for f in actual)];assert d['variables']==[names[j] for j in active]
assert old.get('fixed')==d.get('fixed') and old.get('ranktwo')==d.get('ranktwo')
out={'verified':True,'source':str(source),'reduced_model':str(path),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'reduced_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'steps':records,'remaining_variables':d['variables'],'meaning':'Global zero-set equivalence over every characteristic-zero field via invertible linear shears and nonzero constant pivots; no parameter localization added.','seconds':time.time()-start}
Path('swarm/X34/x30/runs',path.stem+'_affine_audit.json').write_text(json.dumps(out,indent=2)+'\n');print('X33_AFFINE_EXACT_AUDIT_PASS',out['seconds'],flush=True)
