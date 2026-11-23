# Last updated 2026-11-22 21:58 by X41 (Codex), structural assistant
"""Audit ALL rational source/cover coefficients, including rows skipped by an early unit gcd."""
import argparse,gzip,json,hashlib,time,subprocess,resource
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',required=True);ap.add_argument('--prime',type=int,default=65521);args=ap.parse_args();line=args.line;p=args.prime;start=time.time()
def load(s):
    d=json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
    if 'serialized_json_parts' not in d:return d
    raw=b''.join(gzip.decompress((H/'runs'/q['file']).read_bytes()) for q in d['serialized_json_parts'])
    assert hashlib.sha256(raw).hexdigest()==d['serialized_sha256'];return json.loads(raw)
count=0;polys=0;records=[]
def audit(s,names,label):
    global count,polys
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);f=parse(s,c,names);polys+=1
    for co in f.to_dict().values():
        q=Fraction(str(co));assert q.denominator%p,(label,q.denominator);count+=1
def walk(node,source):
    global count
    if isinstance(node,dict):
        if 'W_rational' in node:
            for co in node['W_rational']:assert Fraction(co).denominator%p;count+=1
        for s in node.get('A_reduced_sources',[]):audit(s,['A','B','z'],source+' reduced cover')
        for value in node.values():walk(value,source)
    elif isinstance(node,list):
        for value in node:walk(value,source)
source='guard_rank_elim_'+line+'.json.gz';d=load(source)
for r in d['necessary_polynomials']:audit(r['polynomial'],d['names'],source)
source='guard_offsets_'+line+'.json.gz';d=load(source)
for r in d['rows']:audit(r['polynomial'],d['names'],source)
source='guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else '')+'.json.gz';d=load(source)
for r in d['linear_rows']:
    for s in r['coefficients']:audit(s,d['names'],source)
for source in ['guard_off_finite_'+line+'_p'+str(p)+'.json.gz','guard_on_finite_'+line+'_p'+str(p)+'_sans'+('37' if line=='g_2' else '38')+'.json.gz']:
    d=load(source);walk(d,source)
    for r in d.get('necessary_backgrounds',[]):audit(r['polynomial'],['B','z'],source)
    if 'universal_compatibility' in d:audit(d['universal_compatibility'],['B','z'],source)
    records.append({'file':source,'sha256':hashlib.sha256((H/'runs'/source).read_bytes()).hexdigest()})
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'prime':p,
     'polynomials':polys,'p_unit_coefficients':count,'artifacts':records,'status':'PASS: all rational cover/source coefficients are p-integral, including unused lower coefficients of leading-cover generators'}
(H/'runs'/('guard_full_integrality_'+line+'_p'+str(p)+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(out['status'],'polynomials',polys,'coefficients',count,'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
