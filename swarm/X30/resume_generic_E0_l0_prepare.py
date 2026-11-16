"""Exact pressure/geometry elimination on E=0,L=0, no pressure pivot.

This only forms necessary polynomial conditions and exact resultants;
every original guard and any unresolved boundary factor is retained.
Run only through swarm/sw run X30.
"""
import argparse,gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('--pairs',default='01,02,12,03,23')
a=ap.parse_args();t=time.time();base=Path('swarm/X30/runs')
C=fmpq_mpoly_ctx.get(('h','p','x','y'),ordering='lex');h,p,x,y=C.gens()
texts=''.join((base/'resume_generic_E0simple.ms').read_text().splitlines()[2:]).split(',')
raw=[fmpq_mpoly(s,C) for s in texts[:-1]];F=raw[0]
md=json.loads(gzip.decompress((base/'resume_generic_E0module.json.gz').read_bytes()))
L=fmpq_mpoly(md['extra_lc'],C)
guards=[x,y,y-1,5*y-2,x*(y-1)*(7*y+2)-3*y]
def coefficient(f,idx,k):
    return C.from_dict({tuple(0 if i==idx else z for i,z in enumerate(m)):c
                       for m,c in f.to_dict().items() if m[idx]==k})
def clean(f,gs=guards):
    powers=[]
    for g in gs:
        n=0
        while f:
            q,r=divmod(f,g)
            if r:break
            f=q;n+=1
        powers.append(n)
    if not f:return f,powers,'1'
    den=math.lcm(*(int(c.q) for c in f.coeffs()));f*=den
    content=math.gcd(*(abs(int(c.p)) for c in f.coeffs()))
    return f/content,powers,str(content)+'/'+str(den)
F2=coefficient(F,1,2);unit,rem=divmod(F2,L);assert not rem
F1=coefficient(F,1,1);F0=coefficient(F,1,0);Flin=F1*p+F0
assert F==unit*L*p*p+Flin
rows=[]
for f in raw[1:]:
    assert max(m[0] for m in f.to_dict())<=1
    rows.append((coefficient(f,0,1),coefficient(f,0,0)))
record={'source':'resume_generic_E0simple.ms','L':str(L),'Flinear':str(Flin),
        'F2_over_L':str(unit),'guards':list(map(str,guards)),'rows':[],'linear_degenerate_resultants':[]}
def save():
    blob=gzip.compress(json.dumps(record).encode(),mtime=0);assert len(blob)<1900000
    (base/'resume_generic_E0_l0_elimination.json.gz').write_bytes(blob)
def describe(f):
    return str(f.factor()) if int(f.total_degree())<=30 else 'degree '+str(f.degrees())+' (not factored)'
print('L degrees',L.degrees(),'F1',F1.degrees(),'F0',F0.degrees(),flush=True)
# Necessary tests on the possible identically-zero linear-pressure equation.
dgcd=None
for name,f in [('F1',F1),('F0',F0),('F1+F0',F1+F0)]:
    R=L.resultant(f,'x');R,powers,content=clean(R,[y,y-1,5*y-2])
    record['linear_degenerate_resultants'].append({'name':name,'resultant':str(R),
        'removed_guard_powers':powers,'content':content})
    dgcd=R if dgcd is None else dgcd.gcd(R)
    print('DEGENERATE_RESULTANT',name,'degree',R.degrees(),'gcd',describe(dgcd),
          'seconds',time.time()-t,flush=True);save()
record['linear_degenerate_gcd']=str(dgcd)
common=None
for pair in a.pairs.split(','):
    i,j=map(int,pair);ui,vi=rows[i];uj,vj=rows[j]
    W=ui*vj-uj*vi
    W,wpow,wco=clean(W)
    if not W:
        print('ZERO_MINOR',pair,flush=True);continue
    # Linear resultant formed by homogeneous Horner substitution, with no
    # division by F1; therefore F1=0 cases remain necessary solutions too.
    degree=max(m[1] for m in W.to_dict())
    G=C.constant(0)
    for k in range(degree,-1,-1):
        G=G*(-F0)+coefficient(W,1,k)*F1**(degree-k)
    # The final Horner expression is F1^degree W(-F0/F1).
    # Verify independently by the literal coefficient sum.
    direct=sum((coefficient(W,1,k)*(-F0)**k*F1**(degree-k) for k in range(degree+1)),C.constant(0))
    assert G==direct
    G,gpow,gco=clean(G)
    print('PRESSURE_RESULTANT',pair,'degrees',G.degrees(),'terms',len(G),'seconds',time.time()-t,flush=True)
    R=L.resultant(G,'x');R,rpow,rco=clean(R,[y,y-1,5*y-2])
    common=R if common is None else common.gcd(R)
    record['rows'].append({'pair':pair,'minor':str(W),'minor_guard_powers':wpow,'minor_content':wco,
        'pressure_degree':int(degree),'pressure_resultant':str(G),'pressure_guard_powers':gpow,'pressure_content':gco,
        'x_resultant':str(R),'x_guard_powers':rpow,'x_content':rco})
    record['common_y_gcd']=str(common)
    print('X_RESULTANT',pair,'degree',R.degrees(),'common_factors',describe(common),
          'seconds',time.time()-t,flush=True);save()
print('COMPLETE seconds',time.time()-t,flush=True)
