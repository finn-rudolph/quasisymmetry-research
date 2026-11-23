# Last updated 2026-11-22 20:37 by X41 (Codex), structural assistant
"""Exact B-resultants of necessary guard-line rank minors; no GB or dropped chart."""
import argparse,gzip,json,time,subprocess,resource,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
ap.add_argument('--count',type=int,default=5);args=ap.parse_args();line=args.line;start=time.time()
def load(name):return json.loads(gzip.decompress((H/'runs'/name).read_bytes()))
d2=load('guard_module_'+line+'_d2_rank.json.gz')
d3=load('guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else '')+'.json.gz')
names=d2['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens()
def clean(f):
    if not f:return f,c.constant(1)
    power=min(m[2] for m in f.to_dict());unit=z**power*f.leading_coefficient();q=f/unit
    assert unit*q==f
    return q,unit
sources=[(len(parse(r['polynomial'],c,names)),i,parse(r['polynomial'],c,names)) for i,r in enumerate(d2['maximal_minors'])]
_,base_index,raw=min(sources,key=lambda t:t[:2]);base,unit=clean(raw)
polys=[base];records=[{'source_degree':2,'source_minor_index':base_index,'quotient_by_base':'0','removed_z_unit':str(unit),'polynomial':str(base)}]
options=[];seen={str(base)}
for i,row in enumerate(d3['maximal_minors']):
    f=parse(row['polynomial'],c,names);q,rem=divmod(f,base);assert q*base+rem==f
    rr,u=clean(rem)
    if not rr or str(rr) in seen:continue
    seen.add(str(rr));options.append((len(rr),rr.degrees()[1],i,rr,q,u))
ordered=sorted(options,key=lambda x:x[:3]);chosen=ordered[:args.count-1]
# Include an unanchored minor so vanishing of the smallest first row is not an automatic loophole.
for omit in [0,1]:
    candidate=next((o for o in ordered if omit not in d3['maximal_minors'][o[2]]['rows']),None)
    if candidate is not None and candidate[2] not in [o[2] for o in chosen]:chosen.append(candidate)
for _,_,i,rr,q,u in chosen:
    polys.append(rr);records.append({'source_degree':3,'source_minor_index':i,'quotient_by_base':str(q),
                                    'removed_z_unit':str(u),'polynomial':str(rr)})
print('SELECTED',line,[(len(p),p.degrees()) for p in polys],flush=True)
results=[];tested=[];common=None;status='selected resultants exhausted'
for i,j in itertools.combinations(range(len(polys)),2):
    raw=polys[i].resultant(polys[j],'B')
    if not raw:continue
    result,u=clean(raw);assert result.degrees()[1]==0
    oldcommon=common;common=result if common is None else common.gcd(result)
    tested.append({'pair':[i,j],'terms':len(result),'degrees':list(result.degrees()),'changed_gcd':oldcommon!=common})
    if oldcommon!=common:
        results.append({'pair':[i,j],'removed_z_unit':str(u),'polynomial':str(result)})
    print('RES',line,i,j,'terms',len(result),'degrees',result.degrees(),'common',len(common),common.degrees(),
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    if common.is_constant():status='finite (A,z) common locus: gcd of necessary plane polynomials is1';break
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000 or time.time()-start>50:
        status='Light-work scheduling bound: no finite-projection conclusion';break
output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'names':names,
        'guard':'z!=0','base_minor_source':d2['maximal_minors'][base_index]['rows'],
        'necessary_polynomials':records,'B_resultants':results,'tested_resultants':tested,'common_gcd':str(common),'status':status,
        'scope':'Rank-drop implies every stored plane resultant vanishes. A constant gcd implies a finite common locus in the two-variable plane, not a unit ideal.'}
payload=gzip.compress((json.dumps(output,separators=(',',':'),default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
(H/'runs'/('guard_rank_elim_'+line+'.json.gz')).write_bytes(payload)
print('DONE',status,'bytes',len(payload),flush=True)
