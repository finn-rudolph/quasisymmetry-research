"""Exact unimodular LLL reduction of the constant generator coefficient span.

Run through swarm/sw run X34. Source is untouched. LLL is only a means to
choose row operations: exact U*A=B and det(U)=+-1 are mandatory checks.
"""
import argparse,hashlib,json,math,sys,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly,fmpq_mpoly_ctx,fmpz_mat
sys.path.insert(0,'swarm/X34')
from x33_certify import primitive_scale


def digest(strings):return hashlib.sha256(json.dumps(strings,separators=(',',':')).encode()).hexdigest()

def main():
 ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--tag',required=True)
 ap.add_argument('--max-rows',type=int,default=64);ap.add_argument('--max-columns',type=int,default=20000)
 ap.add_argument('--max-input-bits',type=int,default=4096);ap.add_argument('--delta',type=float,default=.99)
 a=ap.parse_args();assert a.tag.replace('_','').isalnum();assert .25<a.delta<1
 start=time.time();d=json.loads(Path(a.model).read_text());assert d['prime']==0
 names=d['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');fs=[fmpq_mpoly(s,C) for s in d['equations']]
 assert fs and all(fs),'Source requires explicit nonzero equations'
 assert len(fs)<=a.max_rows
 scales=[primitive_scale(f) for f in fs];integral=[f*s for f,s in zip(fs,scales)]
 monomials=sorted({tuple(map(int,m)) for f in integral for m in f.to_dict()},key=lambda m:(sum(m),m))
 assert len(monomials)<=a.max_columns
 ds=[f.to_dict() for f in integral]
 for dd in ds:
  assert all(int(c.denominator)==1 for c in dd.values())
 before=max(abs(int(c.numerator)).bit_length() for dd in ds for c in dd.values())
 assert before<=a.max_input_bits
 A=fmpz_mat([[int(dd.get(m,0)) for m in monomials] for dd in ds])
 print('LLL_START',len(fs),'rows',len(monomials),'columns','maxbits',before,flush=True)
 B,U=A.lll(transform=True,delta=a.delta)
 assert U*A==B,'Returned LLL transform fails exact matrix multiplication'
 det=int(U.det());assert abs(det)==1,'Returned transform is not unimodular'
 polys=[];out_scales=[];kept=[]
 for i in range(B.nrows()):
  f=C.from_dict({m:int(B[i,j]) for j,m in enumerate(monomials) if B[i,j]})
  if not f:continue
  s=primitive_scale(f);polys.append(f*s);out_scales.append(s);kept.append(i)
 order=sorted(range(len(polys)),key=lambda i:(polys[i].total_degree(),len(polys[i]),str(polys[i])))
 outputfs=[polys[i] for i in order];outindices=[kept[i] for i in order];outscales=[out_scales[i] for i in order]
 after=max(abs(int(c.numerator)).bit_length() for f in outputfs for c in f.coeffs())
 proof=dict(source=a.model,source_equations_sha256=digest(d['equations']),input_scales=list(map(str,scales)),
  transformation_U=[[str(U[i,j]) for j in range(U.ncols())] for i in range(U.nrows())],
  determinant=det,output_rows=outindices,output_scales=list(map(str,outscales)),
  removed_zero_rows=sorted(set(range(B.nrows()))-set(outindices)),
  exact_matrix_identity_checked=True,input_rows=A.nrows(),monomial_columns=A.ncols(),
  input_max_bits=before,output_max_bits=after,arithmetic='fmpz_mat exact integer identities')
 out=dict(d);out.update(equations=list(map(str,outputfs)),lll_reduction=proof)
 p=Path('swarm/X34/runs')/(a.tag+'.json');text=json.dumps(out,indent=2)+'\n';assert len(text.encode())<1900000
 p.write_text(text)
 print('EXPORTED',p,'rows',len(outputfs),'maxbits',after,'det',det,'seconds',time.time()-start,flush=True)
if __name__=='__main__':main()
