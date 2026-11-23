# Last updated 2026-11-22 21:14 by X41 (Codex), structural assistant
"""Squarefree union of all explicit guard-line parameter factors, retaining an exact lcm trace."""
import argparse,gzip,json,time,subprocess,resource,hashlib
from pathlib import Path
from flint import fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True);args=ap.parse_args();line=args.line;start=time.time()
def load(path):
    d=json.loads(gzip.decompress(path.read_bytes()))
    if 'serialized_json_parts' not in d:return d
    raw=b''.join(gzip.decompress((H/'runs'/r['file']).read_bytes()) for r in d['serialized_json_parts'])
    assert hashlib.sha256(raw).hexdigest()==d['serialized_sha256'];return json.loads(raw)
sources=['guard_explicit_'+line+'_core.json.gz','guard_explicit_'+line+'_zero.json.gz','guard_off_support_'+line+'.json.gz']
C=fmpq_poly([1]);x=fmpq_poly([0,1]);records=[]
for filename in sources:
    d=load(H/'runs'/filename)
    assert d['status'].startswith(('CORE COMPLETE','ZERO-OFFSET CONTAINER COMPLETE','COMPLETE:'))
    c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    for index,rr in enumerate(d['parameter_factors']):
        f=parse(rr['polynomial'],c,d['names']);assert not any(f.degrees()[:-1]);coeffs=[0]*(f.degrees()[-1]+1)
        for m,co in f.to_dict().items():coeffs[m[-1]]=co
        raw=fmpq_poly(coeffs);assert raw;power=0
        while raw.degree()>0 and not raw[0]:raw,rem=divmod(raw,x);assert not rem;power+=1
        monic=raw/raw[raw.degree()];repeated=monic.gcd(monic.derivative());sq,rem=divmod(monic,repeated);assert not rem
        common=C.gcd(sq);new,rem=divmod(sq,common);assert not rem;C*=new
        records.append({'source_file':filename,'factor_index':index,'label':rr['label'],'z_power_removed':power,
                        'squarefree_degree':int(sq.degree()),'repeated_factor':str(repeated),
                        'gcd_with_previous':str(common),'new_factor':str(new),'combined_degree':int(C.degree())})
        print('FACTOR',rr['label'],'squarefree',sq.degree(),'new',new.degree(),'combined',C.degree(),
              'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS boundary')
assert C and C[0] and C.gcd(C.derivative())==1
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,
     'variable':'x in stored native polynomial strings denotes z=h^-2','degree':int(C.degree()),
     'W_representation':'Product of the new_factor entries in factor_union_trace; every factor is monic and the nonconstant factors are pairwise coprime and squarefree.',
     'factor_union_trace':records,
     'scope':'Every full original normalized stage11 solution on this punctured line has W(h^-2)=0. This is an explicit necessary container, not an assertion that any of its roots is an actual parameter.'}
raw=(json.dumps(out,separators=(',',':'))+'\n').encode();payload=gzip.compress(raw,mtime=0)
if len(payload)>=1900000:
    pieces=[]
    for i,k in enumerate(range(0,len(raw),1600000)):
        name='guard_container_'+line+'_part'+str(i).zfill(3)+'.txt.gz';packed=gzip.compress(raw[k:k+1600000],mtime=0)
        assert len(packed)<1900000;(H/'runs'/name).write_bytes(packed);pieces.append({'file':name,'sha256':hashlib.sha256(packed).hexdigest()})
    payload=gzip.compress(json.dumps({'serialized_json_parts':pieces,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
(H/'runs'/('guard_container_'+line+'.json.gz')).write_bytes(payload)
print('COMPLETE W degree',C.degree(),'tau bound',2*C.degree(),'seconds',round(time.time()-start,3),'bytes',len(payload),flush=True)
