# Last updated 2026-11-22 22:45 by X41 (Codex), structural assistant
"""Parameter resultants excluding the two T background cases off explicit curves."""
import gzip,json,time,subprocess,resource,hashlib,threading,os
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time()
finished=threading.Event()
def heartbeat():
    while not finished.wait(15):
        (H/'runs/stage10_T_parameter_progress.json').write_text(json.dumps({'elapsed':time.time()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})+'\n')
threading.Thread(target=heartbeat,daemon=True).start()
d=json.loads(gzip.decompress((H/'runs/stage10_background_probe.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=c.gens()
P={k:parse(s,c,names) for k,s in d['polynomials'].items()};t=P['T']
ta=c.from_dict({(0,0,m[2],m[3]):co for m,co in t.to_dict().items() if m[0]==1})
tc=c.from_dict({m:co for m,co in t.to_dict().items() if m[0]==0})
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,'T_A_leading':str(ta),'T_constant':str(tc),'substitutions':{},'cases':[]}
def save():
    data=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(data)<1900000
    (H/'runs/stage10_T_parameter.json.gz').write_bytes(data)
def checkrss():assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<3000000,'authorized main local memory boundary'
def storepoly(label,q):
    terms=list(q.to_dict().items());files=[]
    for j in range(0,len(terms),2000):
        part=c.from_dict(dict(terms[j:j+2000]));filename='stage10_T_parameter_'+label+'_'+str(j//2000)+'.json.gz'
        payload=gzip.compress(json.dumps({'names':names,'polynomial':str(part)},separators=(',',':')).encode(),mtime=0);assert len(payload)<1900000
        (H/'runs'/filename).write_bytes(payload);files.append(filename)
    return {'term_count':len(q),'degrees':list(q.degrees()),'sha256_polynomial':hashlib.sha256(str(q).encode()).hexdigest(),'sum_shards':files}
for k in ['J','R','S','L']:
    f=P[k];degree=f.degrees()[0];q=c.constant(0)
    for a in range(degree+1):
        coeff=c.from_dict({(0,m[1],m[2],m[3]):co for m,co in f.to_dict().items() if m[0]==a})
        q+=coeff*(-tc)**a*ta**(degree-a)
    content=None
    for b in range(q.degrees()[1]+1):
        qb=c.from_dict({(0,0,m[2],m[3]):co for m,co in q.to_dict().items() if m[1]==b})
        if qb:content=qb if content is None else content.gcd(qb)
    primitive,rem=divmod(q,content);assert not rem
    out['substitutions'][k]={'A_degree':int(degree),'cleared':str(q),'content':str(content),'primitive':str(primitive)}
    print('SUB',k,'terms',len(q),'primitive',len(primitive),'degrees',primitive.degrees(),'seconds',round(time.time()-start,3),flush=True)
    save();checkrss()
for a,b in [('J','L'),('R','S')]:
    f,g=[parse(out['substitutions'][k]['primitive'],c,names) for k in [a,b]]
    q=f.resultant(g,'B');assert q and q.degrees()[:2]==(0,0)
    print('RESULTANT',a,b,'terms',len(q),'degrees',q.degrees(),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    u,fac=q.factor();check=c.constant(u)
    for f,e in fac:check*=f**e
    assert check==q
    out['cases'].append({'pair':[a,b],'resultant':storepoly(a+'_'+b+'_resultant',q),'unit':str(u),
      'factors':[[storepoly(a+'_'+b+'_factor'+str(j),f),int(e)] for j,(f,e) in enumerate(fac)]})
    print('FACTORS',[(len(f),int(e),list(f.degrees()[2:])) for f,e in fac],flush=True)
    save();checkrss()
finished.set();print('DONE',round(time.time()-start,3),flush=True)
