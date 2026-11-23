# Last updated 2026-11-22 20:24 by X41 (Codex), structural assistant
"""Certify the finite base and projective infinity checks for W47 at a good prime."""
import gzip,json,time,subprocess
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,nmod_poly,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();prime=65521
assert all(prime%k for k in range(2,256))
d=json.loads(gzip.decompress((H/'runs/hzero_rank_container.json.gz').read_bytes()))
e=json.loads(gzip.decompress((H/'runs/hzero_rank_elim.json.gz').read_bytes()))
r=json.loads(gzip.decompress((H/'runs/hzero_rank_refine.json.gz').read_bytes()))
l=json.loads(gzip.decompress((H/'runs/hzero_rank_locus.json.gz').read_bytes()))
probe=json.loads(gzip.decompress((H/'runs/hzero_rank_fibre47_monic_p65521.json.gz').read_bytes()))
assert probe['prime']==prime and probe['status'].startswith('MODULAR ONLY: EMPTY')
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);z,A,B=c.gens();checks=0
def modscalar(s):
    global checks
    q=Fraction(str(s));assert q.denominator%prime
    checks+=1
    return q.numerator%prime*pow(q.denominator%prime,-1,prime)%prime
def moduniv(f):
    assert f.degrees()[1:]==(0,0)
    arr=[0]*(f.degrees()[0]+1)
    for m,co in f.to_dict().items():arr[m[0]]=modscalar(co)
    return nmod_poly(arr,prime)
def leading(f,j):
    deg=f.degrees()[j];dd={}
    for m,co in f.to_dict().items():
        if m[j]==deg:
            mm=list(m);mm[j]=0;dd[tuple(mm)]=co
    return c.from_dict(dd)
W=moduniv(parse(r['branches'][2]['gcd'],c,names));assert W.degree()==47 and W[0]
assert W.gcd(W.derivative())==1
R=parse(d['factors']['R'],c,names);lcR=leading(R,1);a=moduniv(lcR)%W
g,s,t=a.xgcd(W);assert g==1 and s*a+t*W==1
record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
        'prime':prime,'W_mod_coefficients':[int(q) for q in W.coeffs()],
        'R_A_degree':int(R.degrees()[1]),'R_leading_A':str(lcR),
        'R_leading_unit_bezout':[list(map(int,s.coeffs())),list(map(int,t.coeffs()))],
        'minor_tests':[],'minor_normalizations':[]}
for original,ss in zip(l['minors'],e['minors_primitive']):
    true_minor=parse(original['polynomial'],c,names);primitive=parse(ss,c,names)
    k=min(mon[0] for mon in true_minor.to_dict());q=true_minor/z**k;unit=q.leading_coefficient()
    assert true_minor==unit*z**k*primitive and modscalar(unit)!=0
    record['minor_normalizations'].append({'pair':original['pair'],'z_power':k,'rational_unit':str(unit)})
selected=None
for i,ss in enumerate(e['minors_primitive']):
    f=parse(ss,c,names);lc=leading(f,2)
    # Audit every coefficient of the actual finite-cover input, not only its resultant.
    for co in list(R.coeffs())+list(f.coeffs()):modscalar(co)
    N=R.resultant(lc,'A');assert N.degrees()[1:]==(0,0)
    n=moduniv(N)%W;g,s,t=n.xgcd(W)
    row={'minor_index':i,'B_degree':int(f.degrees()[2]),'leading_B':str(lc),'norm':str(N),
         'modular_norm_gcd_degree':int(g.degree())}
    if g==1:
        assert s*n+t*W==1;row['norm_unit_bezout']=[list(map(int,s.coeffs())),list(map(int,t.coeffs()))];selected=i
    record['minor_tests'].append(row)
    print('MINOR',i,'Bdegree',f.degrees()[2],'LCterms',len(lc),'normdegree',N.degrees()[0],
          'modular norm gcd',g.degree(),flush=True)
    if selected is not None:break
assert selected is not None,'No individual monic-cover certificate; simultaneous leading-coefficient ideal must be treated'
# Row0 has original offset degree2, and remains degree2 after all specializations.
src=json.loads(gzip.decompress((H/'runs/hzero_offsets.json.gz').read_bytes()))
oldnames=src['names'];oldctx=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
actual_degrees=[]
for used in probe['original_rows_used']:
    original=parse(src['rows'][used['index']]['polynomial'],oldctx,oldnames)
    degree=max(m[1]+m[2] for m in original.to_dict())
    assert len(used['coefficients'])<=degree+1
    for co in original.coeffs():modscalar(co)
    actual_degrees.append({'index':used['index'],'offset_degree_before_any_reduction':int(degree)})
row0=probe['original_rows_used'][0];assert row0['index']==0 and actual_degrees[0]['offset_degree_before_any_reduction']==2
assert len(row0['coefficients'])==3
lc=nmod_poly([int(q) for q in row0['coefficients'][-1]],prime)
g,s,t=lc.xgcd(W);assert g==1 and s*lc+t*W==1
record.update({'selected_minor':selected,'finite_cover_rank_upper_bound':47*int(R.degrees()[1])*record['minor_tests'][-1]['B_degree'],
               'projective_infinity_row':0,'projective_infinity_degree':2,
               'original_offset_degrees_before_reduction':actual_degrees,
               'infinity_lc':list(map(int,lc.coeffs())),
               'infinity_unit_bezout':[list(map(int,s.coeffs())),list(map(int,t.coeffs()))],
               'checked_input_denominators':checks,
               'scope':'Together with the all-W47 modular replay and finite_projective_lift.md, these checks certify a finite base and exclude both projective delta charts. Independent replay is required.'})
payload=gzip.compress((json.dumps(record,separators=(',',':'),default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
(H/'runs/hzero_rank_finite_cover.json.gz').write_bytes(payload)
print('FINITE COVER AND INFINITY PASSED; rank upper bound',record['finite_cover_rank_upper_bound'],
      'seconds',round(time.time()-start,3),'bytes',len(payload),flush=True)
