# Last updated 2026-11-22 17:01 by X41 (Codex), structural assistant
"""Extract two exact linear consequences and verify their determinant."""
import argparse,gzip,json,subprocess,time,re
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--input',default='offset_rowrank');ap.add_argument('--eliminated',default='offset_eliminate')
ap.add_argument('--tag',default='offset_linear_certificate');ap.add_argument('--target-row',type=int,default=1)
args=ap.parse_args();assert all(re.fullmatch(r'[A-Za-z0-9_]+',s) for s in [args.input,args.eliminated,args.tag])
d=json.loads(gzip.decompress((H/'runs'/(args.input+'.json.gz')).read_bytes()))
old=json.loads(gzip.decompress((H/'runs'/(args.eliminated+'.json.gz')).read_bytes()))
names=old['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
P=next(p for p in d['pivots'] if p['column']==3)
Q=next(s for s in d['steps'] if s['column']==1 and s['row']==args.target_row)
A=[parse(s,c,names) for s in P['coefficients'][3:]]
B=[parse(s,c,names) for s in Q['row_after'][3:]]
det=A[0]*B[1]-A[1]*B[0]
unit,fac=det.factor();check=c.constant(unit)
for f,e in fac:check*=f**e
assert check==det
# Retain ONLY the dependency graph for the two chosen linear equations.
# A discarded duplicate (row 13) was normalized by g*(h+g/4); that factor
# is not an old guard and is not needed anywhere in this certificate.
needed=[s for s in d['steps'] if (s['column'],s['row']) in [(0,args.target_row),(0,3),(0,11),(1,args.target_row)]]
assert len(needed)==4
state={r['index']:[parse(r['coefficients'][j],c,names) for j in [2,3,4,0,1]]
       for r in old['rows'] if r['index'] in [0,args.target_row,3,11]}
for s in needed:
    m,n=[parse(t,c,names) for t in s['multipliers']]
    content=parse(s['removed_content'],c,names)
    after=[parse(t,c,names) for t in s['row_after']]
    assert all(m*r-n*p==content*t for r,p,t in zip(state[s['row']],state[s['pivot']],after))
    state[s['row']]=after
assert state[3][3:]==A and state[args.target_row][3:]==B
before_linear=[s['removed_content'] for s in needed]
for s in before_linear:
    f=parse(s,c,names)
    assert not any(f.degrees()[2:]),'Unexpected background division'
allowed=[parse(s,c,names) for s in ['h0','g0','g0+8*h0','g0+16*h0','g0-2*h0','g0-8*h0']]
allowed={str(p/p.leading_coefficient()) for p in allowed}
observed=set()
selected_base_guards=set(old.get('input_guards',old['base_guards']))
for r in old['rows']:
    if r['index'] in [0,args.target_row,3,11]:
        selected_base_guards.update(r.get('new_parameter_guards',[]))
for s in sorted(selected_base_guards)+before_linear:
    f=parse(s,c,names)
    unit,factors=f.factor()
    for factor,exponent in factors:
        normalized=str(factor/factor.leading_coefficient())
        assert normalized in allowed,('New parameter guard',normalized)
        observed.add(normalized)
record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
        'names':names,'chart_guard':old['chart_guard'],'base_guards':sorted(selected_base_guards),
        'additional_parameter_contents':sorted(set(before_linear)),
        'exact_derivation_steps':needed,
        'audited_parameter_guard_factors':sorted(observed),
        'guard_note':'The unused Gaussian row 13 has a g+4h content. It is absent from this dependency graph and not inverted here.',
        'linear_rows':[[str(a) for a in A],[str(b) for b in B]],
        'determinant_unit':str(unit),'determinant_factors':[[str(f),e] for f,e in fac],
        'scope':'Two exact necessary linear equations on the original C3 chart. Only parameter content was divided in deriving these equations. If their determinant is nonzero, u1=u2=u3=0.'}
payload=gzip.compress((json.dumps(record,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
assert len(payload)<2000000
(H/'runs'/(args.tag+'.json.gz')).write_bytes(payload)
print('linear coefficient terms',[list(map(len,A)),list(map(len,B))],flush=True)
print('determinant factors',[(len(f),int(e),f.degrees()) for f,e in fac],flush=True)
print('parameter contents',record['additional_parameter_contents'],flush=True)
print('saved bytes',len(payload),flush=True)
