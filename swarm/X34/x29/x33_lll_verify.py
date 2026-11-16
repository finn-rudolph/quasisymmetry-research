"""Independent exact verification of LLL generator reduction, no LLL call.

Proves equality of Q-linear generator spans by a checked unimodular
transformation, explicit nonzero rational scalings, and zero rows.
"""
import argparse,hashlib,json,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly,fmpq_mpoly_ctx,fmpz_mat
ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--output');a=ap.parse_args();start=time.time()
d=json.loads(Path(a.model).read_text());r=d['lll_reduction'];s=json.loads(Path(r['source']).read_text())
assert s['prime']==d['prime']==0 and s['variables']==d['variables']
assert hashlib.sha256(json.dumps(s['equations'],separators=(',',':')).encode()).hexdigest()==r['source_equations_sha256']
C=fmpq_mpoly_ctx.get(s['variables'],ordering='degrevlex');fs=[fmpq_mpoly(t,C) for t in s['equations']]
scales=list(map(fmpq,r['input_scales']));assert len(scales)==len(fs) and all(scales)
inputs=[f*c for f,c in zip(fs,scales)];assert all(all(int(c.denominator)==1 for c in f.coeffs()) for f in inputs)
U=fmpz_mat([[int(x) for x in row] for row in r['transformation_U']]);assert U.nrows()==U.ncols()==len(fs)
det=int(U.det());assert det==r['determinant'] and abs(det)==1
rows=r['output_rows'];zeros=r['removed_zero_rows'];assert sorted(rows+zeros)==list(range(len(fs)))
assert len(rows)==len(set(rows)) and len(zeros)==len(set(zeros))
outs=list(map(fmpq,r['output_scales']));assert len(outs)==len(rows)==len(d['equations']) and all(outs)
positions={row:j for j,row in enumerate(rows)}
for i in range(len(fs)):
 p=sum((int(U[i,j])*f for j,f in enumerate(inputs)),C.constant(0))
 if i in positions:
  j=positions[i];assert outs[j]*p==fmpq_mpoly(d['equations'][j],C)
 else:assert not p
actual_in=max(abs(int(c.numerator)).bit_length() for f in inputs for c in f.coeffs())
outputfs=[fmpq_mpoly(t,C) for t in d["equations"]]
assert all(all(int(c.denominator)==1 for c in f.coeffs()) for f in outputfs)
actual_out=max(abs(int(c.numerator)).bit_length() for f in outputfs for c in f.coeffs())
assert actual_in==r["input_max_bits"] and actual_out==r["output_max_bits"]
assert len({tuple(m) for f in inputs for m in f.to_dict()})==r["monomial_columns"]
result=dict(result='EXACT_Q_GENERATOR_SPAN_EQUALITY_PASS',source=r['source'],target=a.model,
 all_polynomial_identities_checked=True,unimodular_determinant=det,input_generators=len(fs),output_generators=len(rows),
 coefficient_height_before_bits=r['input_max_bits'],coefficient_height_after_bits=r['output_max_bits'],
 no_solver_and_no_new_exclusion=True,seconds=time.time()-start)
if a.output:
 p=Path(a.output);assert p.resolve().is_relative_to(Path('swarm/X34').resolve());p.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result),flush=True)
