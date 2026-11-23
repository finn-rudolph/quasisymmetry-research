# Last updated 2026-11-22 18:24 by X41 (Codex), structural assistant
"""Factor exact linear-offset consequences and their minors, retaining guards."""
import gzip,json,subprocess,time,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/hzero_offset_module.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);one=c.constant(1);start=time.time()
lines=[];seen=set();used_contents=[]
for row in d['initial']:
    pp=[parse(s,c,names) for s in row['coefficients']]
    if not any(pp[:3]):lines.append(('initial_'+str(row['index']),pp[3:]))
for i,s in enumerate(d['steps']):
    if s['column']>=3:continue
    content=parse(s['removed_content'],c,names)
    assert len(content)==1 and not any(content.degrees()[1:]),('NEW GUARD',str(content))
    used_contents.append(str(content))
    pp=[parse(t,c,names) for t in s['row_after']]
    if not any(pp[:3]) and any(pp[3:]):lines.append(('step_'+str(i),pp[3:]))
unique=[]
for lab,L in lines:
    factor=next(a.leading_coefficient() for a in L if a)
    L=[a/factor for a in L];key=tuple(map(str,L))
    if key not in seen:unique.append((lab,L));seen.add(key)
print('EXACT TAU-ONLY LINEAR ROWS',len(unique),flush=True)
records=[];common=None
for (i,(lab,A)),(j,(lab2,B)) in itertools.combinations(enumerate(unique),2):
    det=A[0]*B[1]-A[1]*B[0]
    if not det:continue
    common=det if common is None else common.gcd(det)
    unit,fac=det.factor();check=c.constant(unit)
    for q,m in fac:check*=q**m
    assert check==det
    records.append({'pair':[i,j],'polynomial':str(det),'factorization':[[str(q),int(m)] for q,m in fac]})
    print('MINOR',i,j,'terms',len(det),'factors',[(len(q),int(m),q.degrees()) for q,m in fac],flush=True)
print('ALL MINOR GCD',common,flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
     'guard':'tau!=0 only','linear_rows':[{'source':lab,'coefficients':list(map(str,L))} for lab,L in unique],
     'tau_unit_contents':used_contents,'minors':records,'minor_gcd':str(common),
     'scope':'Every linear equation follows on tau!=0 without background divisions. Rank-drop locus is defined by ALL minors, not merely their gcd.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
assert len(payload)<2000000
(H/'runs/hzero_offset_factors.json.gz').write_bytes(payload)
print('DONE seconds',round(time.time()-start,3),'bytes',len(payload),flush=True)
