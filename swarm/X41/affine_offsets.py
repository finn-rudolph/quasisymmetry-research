# Last updated 2026-11-22 16:56 by X41 (Codex), structural assistant
"""LIGHT exact deviation analysis on unconditional affine10; never runs GB.
Use via swarm/sw run X41 after root authorization. All low formulas are used
only as an invertible coordinate shift, never imposed as equations.
"""
import argparse,gzip,hashlib,json,subprocess,time,resource,re
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse,clean
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--input',default='affine10')
ap.add_argument('--tag',default='affine_offsets')
args=ap.parse_args()
assert all(re.fullmatch(r'[A-Za-z0-9_]+',s) for s in [args.input,args.tag])
source=H/'runs'/(args.input+'.json.gz')
data=json.loads(gzip.decompress(source.read_bytes()))
names=['h0','g0','u1','u2','u3','a2v','a3v']
c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
h,g,u1,u2,u3,a2,a3=c.gens();zero=c.constant(0);one=c.constant(1)
D=12*g
S=8*a2+8*h**3-14*h*h*g+g**3+8*h-6*g
N=3*g**4-18*h*g**3-18*h*h*g*g+180*h**3*g-96*h**4-16*g*g+108*h*g-96*h*h
images={'vs1':D*u2+12*S,'vr2':D*u1+6*g*(g-4*h),
        'vr3':D*u3+24*(g-4*h)*a2+N}
oldnames=['h0','g0','vs1','vr2','vr3','a2v','a3v']
old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
guards=set(data['guards']);records=[];linears=[];start=time.time()
print('SOURCE',hashlib.sha256(source.read_bytes()).hexdigest(),flush=True)
for k,row in enumerate(data['rows']):
    f=parse(row['polynomial'],old,oldnames)
    grouped={}
    for mon,co in f.to_dict().items():
        e=mon[2:5];mm=mon[:2]+(0,0,0)+mon[5:]
        grouped.setdefault(e,{})[mm]=co
    d=max(map(sum,grouped),default=0)
    out=zero
    for ex,co in grouped.items():
        term=c.from_dict(co)*D**(d-sum(ex))
        for n,e in zip(['vs1','vr2','vr3'],ex):
            if e:term*=images[n]**e
        out+=term
    out=clean(out,c,guards)
    mons=out.to_dict();normal_degree=max((sum(m[2:5]) for m in mons),default=-1)
    constant=c.from_dict({m:co for m,co in mons.items() if not any(m[2:5])})
    min_offset=[min((m[j] for m in mons),default=0) for j in range(2,5)]
    coeff=[]
    for j in range(2,5):
        dd={}
        for m,co in mons.items():
            if sum(m[2:5])==1 and m[j]==1:
                mm=list(m);mm[j]=0;dd[tuple(mm)]=co
        coeff.append(c.from_dict(dd))
    direct=not constant and normal_degree==1
    if direct:linears.append(coeff)
    rec={'index':k,'stage':row['stage'],'label':row['label'],'normal_degree':normal_degree,
         'terms':len(out),'constant_terms':len(constant),'common_offset_monomial':min_offset,
         'direct_linear':direct,'polynomial':str(out),
         'linear_coefficients':[str(z) for z in coeff]}
    records.append(rec)
    print('ROW',k,row['stage'],row['label'],'degree',normal_degree,'terms',len(out),
          'constant',len(constant),'common',min_offset,'DIRECT_LINEAR',direct,flush=True)
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:
        print('SOFT LIMIT 200MB crossed; stopping light analysis with partial record',flush=True)
        break
print('DIRECT LINEAR ROW COUNT',len(linears),'seconds',round(time.time()-start,3),
      'maxrss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
minors=[]
if len(linears)>=3:
    import itertools
    for idx in itertools.combinations(range(len(linears)),3):
        A,B,C=[linears[i] for i in idx]
        det=A[0]*(B[1]*C[2]-B[2]*C[1])-A[1]*(B[0]*C[2]-B[2]*C[0])+A[2]*(B[0]*C[1]-B[1]*C[0])
        if det:
            parameter_only=not any(det.degrees()[2:])
            minors.append({'rows':idx,'terms':len(det),'parameter_only':parameter_only,'polynomial':str(det)})
            print('NONZERO LINEAR MINOR',idx,'terms',len(det),'parameter_only',parameter_only,flush=True)
            if parameter_only:break
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'names':names,'offsets':['vr2-(g0-4*h0)/2','vs1-candidate','vr3-candidate'],
     'guards':sorted(guards),'rows':records,'linear_minors':minors,
     'scope':'Exact invertible deviation coordinate change on g0!=0; no low relation imposed.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
assert len(payload)<2000000,len(payload)
path=H/'runs'/(args.tag+'.json.gz');path.write_bytes(payload)
print('SAVED',path,'bytes',len(payload),'sha256',hashlib.sha256(payload).hexdigest(),flush=True)
