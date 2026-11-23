# Last updated 2026-11-22 18:21 by X41 (Codex), structural assistant
"""Invertible offset change for the unconditional ORIGINAL h=0 system."""
import gzip,json,subprocess,time,resource,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from schur import primitive
H=Path(__file__).resolve().parent;source=H/'runs/hzero_affine_probe.json.gz'
d=json.loads(gzip.decompress(source.read_bytes()));oldnames=d['names']
old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
names=['tau','u','v','a2v','a3v'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
t,u,v,X,Y=c.gens();zero=c.constant(0);D=2*t
Snum=D*u+16*X+2*t**3-12*t
Nnum=D*v+14*t-t**3-16*X
rows=[];start=time.time()
for k,row in enumerate(d['rows']):
    f=parse(row['polynomial'],old,oldnames);groups={}
    for mon,co in f.to_dict().items():
        assert not any(mon[5:])
        mm=(mon[0],0,0,mon[3],mon[4])
        groups.setdefault((mon[1],mon[2]),{})[mm]=co
    degree=max(sum(ex) for ex in groups);out=zero
    for (i,j),terms in groups.items():out+=c.from_dict(terms)*D**(degree-i-j)*Snum**i*Nnum**j
    power=min(mon[0] for mon in out.to_dict());raw=out
    out=primitive(out/t**power);normalization=raw/out
    assert len(normalization)==1 and not any(normalization.degrees()[1:])
    constant=c.from_dict({m:co for m,co in out.to_dict().items() if m[1]==m[2]==0})
    nd=max(m[1]+m[2] for m in out.to_dict())
    coeff=[]
    for j in [1,2]:
        a={}
        for m,co in out.to_dict().items():
            if m[1]+m[2]==1 and m[j]==1:
                mm=list(m);mm[j]=0;a[tuple(mm)]=co
        coeff.append(c.from_dict(a))
    rows.append({'index':k,'labels':row['labels'],'polynomial':str(out),
                 'tau_unit_normalization':str(normalization),'offset_degree':int(nd),
                 'constant_terms':len(constant),'linear_coefficients':[str(p) for p in coeff]})
    print('ROW',k,row['labels'],'degree',nd,'terms',len(out),'constant',len(constant),flush=True)
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('Light RSS bound')
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
     'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
     'guard':'tau!=0 only','offsets':{'u':'S-(8*a2v/tau+tau^2-6)','v':'N-(7-tau^2/2-8*a2v/tau)'},
     'rows':rows,'scope':'Exact invertible shift, tau-unit clearing only; no candidate relation imposed.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
assert len(payload)<2000000,len(payload)
(H/'runs/hzero_offsets.json.gz').write_bytes(payload)
print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),
      'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
