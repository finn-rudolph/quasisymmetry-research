# Last updated 2026-11-22 21:10 by X41 (Codex), structural assistant
"""Explicit off-linear-support containers using exact factor branches of plane resultants."""
import argparse,gzip,json,time,subprocess,resource,itertools,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True);args=ap.parse_args();line=args.line;start=time.time()
d=json.loads(gzip.decompress((H/'runs'/('guard_plane_factors_'+line+'.json.gz')).read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens()
rows=d['quotient_factorizations'];quotients=[parse(r['quotient'],c,names) for r in rows]
factorlists=[[parse(p,c,names) for p,e in r['factors']] for r in rows]
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'names':names,
     'common_support_cube':d['common'],'branches':[],'parameter_factors':[],
     'scope':'Every common zero of the plane equations with support cube nonzero annihilates the product of these nonzero univariate factors. No irreducibility assumption is needed beyond the replayed factor products and pairwise gcd checks.'}
def save(status):
    out['status']=status;raw=(json.dumps(out,separators=(',',':'),default=int)+'\n').encode();payload=gzip.compress(raw,mtime=0);tag='guard_off_support_'+line
    if len(payload)>=1900000:
        pieces=[]
        for i,k in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(i).zfill(3)+'.txt.gz';packed=gzip.compress(raw[k:k+1600000],mtime=0)
            assert len(packed)<1900000;(H/'runs'/name).write_bytes(packed);pieces.append({'file':name,'sha256':hashlib.sha256(packed).hexdigest()})
        payload=gzip.compress(json.dumps({'serialized_json_parts':pieces,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload)
def add(f,label):
    assert f and f.degrees()[:2]==(0,0);f=f/f.leading_coefficient()
    out['parameter_factors'].append({'label':label,'polynomial':str(f),'degree':int(f.degrees()[2])})
try:
    for i,F in enumerate(factorlists[0]):
        if F.degrees()[0]==0:
            add(F,'parameter factor of first quotient '+str(i));continue
        choices=[]
        for j in range(1,len(quotients)):
            gg=F.gcd(quotients[j])
            if gg.degrees()[0]!=0:continue
            cost=sum(F.degrees()[0]*G.degrees()[2]+G.degrees()[0]*F.degrees()[2] for G in factorlists[j])
            choices.append((cost,j,gg))
        assert choices,'Need a deterministic linear combination to cover this factor'
        _,j,gg=min(choices,key=lambda t:t[:2]);branch={'first_factor_index':i,'first_factor':str(F),'other_quotient_index':j,
                                                   'pair_gcd':str(gg),'factor_resultants':[]}
        out['branches'].append(branch)
        for k,G in enumerate(factorlists[j]):
            label='branch '+str(i)+' other '+str(j)+' factor '+str(k)
            if G.degrees()[0]==0:
                add(G,label+' parameter factor');continue
            assert F.gcd(G).degrees()[0]==0
            print('START',label,'Adegrees',F.degrees()[0],G.degrees()[0],'zdegrees',F.degrees()[2],G.degrees()[2],flush=True)
            R=F.resultant(G,'A');assert R and R.degrees()[:2]==(0,0)
            branch['factor_resultants'].append({'other_factor_index':k,'other_factor':str(G),'resultant':str(R)})
            add(R,label);rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            print('RESULT',label,'degree',R.degrees()[2],'seconds',round(time.time()-start,3),'rss',rss,flush=True)
            save('PARTIAL factor branches; no full off-support container yet')
            if rss>200000:raise RuntimeError('Light RSS boundary; completed factors saved, no full-container conclusion')
    save('COMPLETE: product of the listed factors is an explicit off-support z-container')
    print('DONE factors',len(out['parameter_factors']),'sum degrees',sum(r['degree'] for r in out['parameter_factors']),
          'seconds',round(time.time()-start,3),flush=True)
except Exception as exc:
    out['error']=str(exc);save('UNRESOLVED: '+str(exc));raise
