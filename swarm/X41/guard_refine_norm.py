# Last updated 2026-11-22 21:20 by X41 (Codex), structural assistant
"""Intersect branchwise exact resultant bounds for the off-support guard-line locus."""
import argparse,gzip,json,time,subprocess,resource,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
args=ap.parse_args();line=args.line;start=time.time()
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
old=load('guard_off_support_'+line+'.json.gz');extra=load('guard_refine_plane_'+line+'.json.gz')
names=old['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens()
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'names':names,
     'branches':[],'parameter_factors':[],'scope':'Off-support only. Each branchwise gcd intersects two necessary univariate bounds. The union of branches is their product; no resultant root is asserted actual.'}
def save(status):
    out['status']=status;raw=(json.dumps(out,separators=(',',':'),default=int)+'\n').encode();payload=gzip.compress(raw,mtime=0)
    tag='guard_refine_norm_'+line
    if len(payload)>=1900000:
        parts=[]
        for i,k in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(i).zfill(3)+'.txt.gz';p=gzip.compress(raw[k:k+1600000],mtime=0)
            assert len(p)<1900000;(H/'runs'/name).write_bytes(p);parts.append({'file':name,'sha256':hashlib.sha256(p).hexdigest()})
        payload=gzip.compress(json.dumps({'serialized_json_parts':parts,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload)
for branch in old['branches']:
    F=parse(branch['first_factor'],c,names);bound=c.constant(1)
    for rr in branch['factor_resultants']:bound*=parse(rr['resultant'],c,names)
    choices=[]
    for i,e in enumerate(extra['extra_resultants']):
        V=parse(e['quotient'],c,names)
        if F.gcd(V).degrees()[0]:continue
        cost=sum(F.degrees()[0]*parse(g,c,names).degrees()[2]+parse(g,c,names).degrees()[0]*F.degrees()[2] for g,k in e['factors'])
        choices.append((cost,i))
    assert choices;_,ei=min(choices);e=extra['extra_resultants'][ei]
    rec={'first_factor_index':branch['first_factor_index'],'first_factor':str(F),'old_bound':str(bound),
         'extra_index':ei,'extra_pair':e['pair'],'new_factor_resultants':[]};out['branches'].append(rec)
    new=c.constant(1)
    for j,(gs,k) in enumerate(e['factors']):
        G=parse(gs,c,names)
        print('START branch',branch['first_factor_index'],'factor',j,'Adegrees',F.degrees()[0],G.degrees()[0],flush=True)
        R=F.resultant(G,'A') if G.degrees()[0] else G
        assert R and R.degrees()[:2]==(0,0);new*=R
        rec['new_factor_resultants'].append({'factor':gs,'resultant':str(R),'degree':int(R.degrees()[2])})
        print('NORM degree',R.degrees()[2],'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        save('PARTIAL: only completed branch bounds are available')
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS boundary')
    common=bound.gcd(new);assert common and common.degrees()[:2]==(0,0)
    common=common/common.leading_coefficient();rec['new_bound']=str(new);rec['intersection']=str(common)
    out['parameter_factors'].append({'label':'refined off-support branch '+str(branch['first_factor_index']),
                                    'polynomial':str(common),'degree':int(common.degrees()[2])})
    print('REFINED BRANCH',branch['first_factor_index'],'degree',common.degrees()[2],flush=True)
    save('PARTIAL: completed branches only')
save('COMPLETE: product of the listed factors is an explicit off-support z-container')
print('COMPLETE',line,'degrees',[r['degree'] for r in out['parameter_factors']],'seconds',round(time.time()-start,3),flush=True)
