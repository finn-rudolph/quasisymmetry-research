# Last updated 2026-11-22 17:01 by X41 (Codex), structural assistant
"""Authorized light exact elimination of the one linear offset row; no GB."""
import argparse,gzip,json,hashlib,subprocess,time,resource,re
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse,clean,clear_substitution
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--input',default='affine_offsets');ap.add_argument('--tag',default='offset_eliminate')
args=ap.parse_args();assert all(re.fullmatch(r'[A-Za-z0-9_]+',s) for s in [args.input,args.tag])
source=H/'runs'/(args.input+'.json.gz')
d=json.loads(gzip.decompress(source.read_bytes()));names=d['names']
c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);gen=c.gens();zero=c.constant(0)
linear=next(r for r in d['rows'] if r['direct_linear'])
f=parse(linear['polynomial'],c,names);j=names.index('u3');C=f.derivative(j);B=f-C*gen[j]
assert not any(C.degrees()[2:5]);assert C.degrees()[5]==1
print('CHART u3 pivot, parameter/background coefficient terms',len(C),'degrees',C.degrees(),flush=True)
base_guards=set(d['guards']);records=[];coeffs=[];seen=set();start=time.time()
for row in d['rows']:
    if row['constant_terms'] or row['normal_degree']>2 or row['polynomial'] in seen:continue
    seen.add(row['polynomial']);f=parse(row['polynomial'],c,names)
    f=clear_substitution(f,j,C,B,c)
    if not f:continue
    # Only remove factors of the ALREADY INVERTED pivot, and parameter content.
    while True:
        div=f.gcd(C)
        if div.is_constant():break
        f=f/div
    row_guards=set()
    f=clean(f,c,row_guards)
    base_guards.update(row_guards)
    column=[zero]*5
    exponents=[(1,0),(0,1),(2,0),(1,1),(0,2)]
    grouped=[{} for e in exponents]
    for mon,co in f.to_dict().items():
        assert mon[4]==0
        e=mon[2:4];assert e in exponents,(row['label'],e)
        mm=mon[:2]+(0,0,0)+mon[5:]
        grouped[exponents.index(e)][mm]=co
    column=[c.from_dict(a) for a in grouped]
    coeffs.append(column)
    records.append({'index':row['index'],'stage':row['stage'],'label':row['label'],
                    'polynomial':str(f),'coefficient_order':['u1','u2','u1^2','u1*u2','u2^2'],
                    'coefficients':[str(a) for a in column],
                    'new_parameter_guards':sorted(row_guards)})
    print('REDUCED',row['index'],row['label'],'terms',len(f),'coefficient terms',[len(a) for a in column],
          'elapsed',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:break
# The necessary projective-direction equations for each pair: e2=r*e1,
# L_i(r)+e1 Q_i(r)=0. Store coefficients of L_i Q_j-L_j Q_i in r.
ratios=[]
if coeffs:
    a=coeffs[0];La=a[:2];Qa=a[2:]
    for k,b in enumerate(coeffs[1:4],1):
        Lb=b[:2];Qb=b[2:];R=[zero]*4
        for i in range(2):
            for j in range(3):R[i+j]+=La[i]*Qb[j]-Lb[i]*Qa[j]
        common=None
        for f in R:
            if f:common=f if common is None else common.gcd(f)
        # Record common factors rather than silently removing them: they can
        # contain the very backgrounds on which an extra branch lives.
        rec={'pair':[records[0]['index'],records[k]['index']],
             'ratio_coefficients':[str(z) for z in R],
             'common_background_factor':str(common) if common is not None else '0',
             'infinity_direction_consistency':str(La[1]*Qb[2]-Lb[1]*Qa[2])}
        ratios.append(rec)
        print('RATIO PAIR',rec['pair'],'coefficient terms',[len(z) for z in R],
              'common terms',len(common) if common else 0,'seconds',round(time.time()-start,3),flush=True)
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'names':names,'chart_guard':str(C),'u3_numerator':str(-B),'base_guards':sorted(base_guards),
     'input_guards':d['guards'],
     'rows':records,'ratio_necessary_equations':ratios,
     'scope':'Equivalent zero-offset row subsystem on C!=0; nonzero-constant rows still required; no branch excluded.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
assert len(payload)<2000000,len(payload)
p=H/'runs'/(args.tag+'.json.gz');p.write_bytes(payload)
print('SAVED',p,'bytes',len(payload),'elapsed',round(time.time()-start,3),
      'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
