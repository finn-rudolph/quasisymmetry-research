# Last updated 2026-11-22 20:54 by X41 (Codex), structural assistant
"""Finite generic-z model and projective infinity checks for an original guard-line replay."""
import argparse,gzip,json,time,subprocess
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
ap.add_argument('--prime',type=int,default=65521);args=ap.parse_args();line=args.line;p=args.prime
assert p==65521 and all(p%k for k in range(2,256));start=time.time()
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
el=load('guard_rank_elim_'+line+'.json.gz');src=load('guard_offsets_'+line+'.json.gz')
probe=load('guard_function_'+line+'_p'+str(p)+'.json.gz');assert probe['status']=='GENERIC EMPTY: original scalar equations have unit gcd'
names=el['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens();count=0
def audit(f):
    global count
    for co in f.coeffs():assert int(co.denominator)%p;count+=1
def nonzero_mod(f):
    audit(f)
    return any(int(co.numerator)%p for co in f.coeffs())
T=parse(probe['reduced_A_support'],c,names);D=T.derivative(0);C=T-D*A
assert T.degrees()[0]==1 and D.degrees()[:2]==(0,0) and C.degrees()[0]==0
assert nonzero_mod(D)
cover_index=probe['finite_B_cover']['source_index'];base=parse(el['necessary_polynomials'][cover_index]['polynomial'],c,names);audit(base)
degree_A=base.degrees()[0];raw=c.constant(0)
for m,co in base.to_dict().items():raw+=co*(-C)**m[0]*D**(degree_A-m[0])*B**m[1]*z**m[2]
degree_B=raw.degrees()[1];assert degree_B==probe['finite_B_cover']['degree']==probe['B_rank']
lc=c.from_dict({(m[0],0,m[2]):co for m,co in raw.to_dict().items() if m[1]==degree_B})
assert lc.degrees()[:2]==(0,0) and nonzero_mod(lc)
audit(raw)
# Degree comparison is performed on the rational original offset polynomials before reduction.
n=len(src['normal_names']);old=fmpq_mpoly_ctx.get(src['names'],ordering=Ordering.lex);degrees=[];infinity=None
units={(r['extension_phase'],r['element']):r['inverse'] for r in probe['unit_inverses']}
for rr in probe['original_rows']:
    f=parse(src['rows'][rr['index']]['polynomial'],old,src['names']);audit(f)
    degree=max(sum(m[:n]) for m in f.to_dict());assert len(rr['polynomial'])<=degree+1
    degrees.append({'source_index':rr['index'],'offset_degree_before_reduction':int(degree),'modular_delta_degree':len(rr['polynomial'])-1})
    if degree>0 and len(rr['polynomial'])==degree+1 and ('B',rr['polynomial'][-1]) in units and infinity is None:
        infinity={'source_index':rr['index'],'degree':int(degree),'leading_coefficient':rr['polynomial'][-1],
                  'inverse':units[('B',rr['polynomial'][-1])]}
assert infinity is not None,'Missing projective infinity unit certificate'
matrix=load('guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else '')+'.json.gz')
for row in matrix['linear_rows']:
    for s in row['coefficients']:audit(parse(s,c,names))
assert probe['rank']==n-1
output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'prime':p,
        'DVR':'Z[z] localized at its height-one prime (p); fraction field Q(z), residue field Fp(z)',
        'A_support':str(T),'A_leading_unit':str(D),'A_constant':str(C),'B_cover_source_index':cover_index,
        'B_cover_A_clearing_power':int(degree_A),'B_cover_polynomial':str(raw),'B_leading_unit':str(lc),
        'finite_cover_rank':int(degree_B),'matrix_rank':probe['rank'],'normal_count':n,
        'original_degrees':degrees,'infinity_unit':infinity,'checked_rational_denominators':count,
        'scope':'Together with complete generic-field arithmetic and the finite/properness proof, excludes geometric generic-z points on the rank-drop support. Not an all-z emptiness assertion.'}
payload=gzip.compress((json.dumps(output,separators=(',',':'),default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
(H/'runs'/('guard_function_cover_'+line+'.json.gz')).write_bytes(payload)
print('FINITE MODEL PASSED',line,'rank',degree_B,'infinity row',infinity['source_index'],'degree',infinity['degree'],
      'denominators',count,'seconds',round(time.time()-start,3),flush=True)
