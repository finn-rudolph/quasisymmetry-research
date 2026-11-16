"""Independent inverse-substitution audit of the proposed generic coordinates."""
import argparse,gzip,hashlib,json,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('stem');args=ap.parse_args();start=time.time();b=Path('swarm/X30/runs')
d=json.load(gzip.open(b/(args.stem+'.json.gz'),'rt'));sp=b/d['source'];assert hashlib.sha256(sp.read_bytes()).hexdigest()==d['source_sha256'];src=json.load(gzip.open(sp,'rt'))
N=fmpq_mpoly_ctx.get(d['variables'],ordering='lex');ns,HH,Q,B,A,V=N.gens();O=fmpq_mpoly_ctx.get(src['variables'],ordering='lex');sat,h,p,w,x,y=O.gens();S=y-1
hy=int(d['substitution']['h'].split('y^')[1].split('*')[0]);hs=int(d['substitution']['h'].split('(y-1)^')[1]);shift=d['substitution']['y']=='s+1'
def inverse_clear(f):
    rows=list(zip(f.monoms(),f.coeffs()));assert all(m[0]==0 for m,c in rows)
    ey=[-hy*int(m[1])+2*int(m[2])-int(m[4])+(int(m[5]) if not shift else 0) for m,c in rows]
    es=[-hs*int(m[1])-int(m[3])+int(m[4])+(int(m[5]) if shift else 0) for m,c in rows]
    dy=max(0,-min(ey));ds=max(0,-min(es));yp=[y**k for k in range(max(ey)+dy+1)];ss=[S**k for k in range(max(es)+ds+1)];out=O.constant(0)
    for (m,c),j,k in zip(rows,ey,es):out+=O.from_dict({(0,int(m[1]),int(m[2]),int(m[3]),int(m[4]),0):c})*yp[j+dy]*ss[k+ds]
    return out,dy,ds
guards=[fmpq_mpoly(s,N) for s in d['guard_factors']];records=[]
for i,(text,rec) in enumerate(zip(d['equations'][:-1],d['rows'])):
    raw=fmpq_mpoly(text,N)/fmpq(rec['rational_multiplier'])
    for unit,k in zip(guards,rec['removed_guards']):raw*=unit**k
    value,dy,ds=inverse_clear(raw);original=fmpq_mpoly(src['equations'][i],O)
    assert value==original*y**(dy+rec['clear_y'])*S**(ds+rec['clear_y_minus_one'])
    records.append({'row':i,'inverse_clear_y':dy,'inverse_clear_s':ds});print('INVERSE_ROW_PASS',i,time.time()-start,flush=True)
newg=N.constant(1)
for unit in guards:newg*=unit
assert newg==fmpq_mpoly(d['guard'],N) and fmpq_mpoly(d['equations'][-1],N)==ns*newg-1
oldg=x*y*(2*y-1-w)*(2*y-2-w)*(y-1-w)*(x*S*(3*y-2*w)-y)
assert fmpq_mpoly(src['equations'][-1],O)==sat*oldg-1
back,dy,ds=inverse_clear(newg);assert y*y*back==oldg*y**dy*S**ds
out={'verified':True,'stem':args.stem,'rows':records,'guard_identity':'old_guard=y^2*new_guard under forward map','seconds':time.time()-start,
     'scope':'exact equivalent equations only on original generic guard and y!=1; no zero-set assertion'}
(b/(args.stem+'_audit.json')).write_text(json.dumps(out,indent=2));print('EXACT_GENERIC_COORDINATE_AUDIT_PASS',out,flush=True)
