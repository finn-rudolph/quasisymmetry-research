"""Exact Q guarded-boundary projections for the E0 main necessary minors.

This diagnoses the residual modular projection factors; it is not by
itself a proof that those factors lift or exhaust actual common zeros.
"""
import gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,nmod_poly
base=Path('swarm/X30/runs');start=time.time();d=json.load(gzip.open(base/'resume_generic_E0module.json.gz','rt'))
C=fmpq_mpoly_ctx.get(['x','y'],ordering='lex');x,y=C.gens();F=[fmpq_mpoly(r['poly'],C) for r in d['minors']]
L=fmpq_mpoly(d['extra_lc'],C);Z=x*(y-1)*(7*y+2)-3*y;guards=[y,y-1,5*y-2]
projection=json.load(open(base/'resume_generic_E0_mod_projection.json'));prime=projection['prime'];old=nmod_poly(projection['remaining_ascending'],prime)
def clean(f):
    powers=[]
    for u in guards:
        k=0
        while f:
            q,r=divmod(f,u)
            if r:break
            f=q;k+=1
        powers.append(k)
    if not f:return f,powers,'1'
    den=math.lcm(*(int(c.denominator) for c in f.coeffs()));content=math.gcd(*(abs(int(c*den)) for c in f.coeffs()));scale=C.constant(den)/C.constant(content)
    return f*scale,powers,str(scale)
def mod(f):
    assert all(m[0]==0 for m in f.monoms());cs=[0]*(int(f.degrees()[1])+1)
    for m,c in zip(f.monoms(),f.coeffs()):cs[int(m[1])]=int(c.numerator)%prime*pow(int(c.denominator)%prime,-1,prime)%prime
    return nmod_poly(cs,prime)
out={'source':'resume_generic_E0module.json.gz','boundaries':{},'prime':prime,'remaining_mod_degree':old.degree()};covered=nmod_poly([1],prime)
for label,G in [('x0',x),('Z',Z),('L',L)]:
    records=[];common=None
    for idx,f in list(enumerate(F))+[('01sum',F[0]+F[1]),('01sum2',F[0]+2*F[1]),('12sum',F[1]+F[2])]:
        raw=G.resultant(f,'x');r,powers,scale=clean(raw);restored=r/C.constant(scale)
        for u,k in zip(guards,powers):restored*=u**k
        assert restored==raw
        common=r if common is None else common.gcd(r)
        records.append({'minor':idx,'resultant':str(r),'removed_guard_powers':powers,'multiplier':scale})
        print('GUARD_PROJECTION',label,idx,'degree',int(r.degrees()[1]) if r else -1,'common',int(common.degrees()[1]) if common else -1,'seconds',time.time()-start,flush=True)
    common,powers,scale=clean(common);assert not any(powers)
    modular=mod(common);hit=old.gcd(modular);covered=covered*hit//covered.gcd(hit)
    out['boundaries'][label]={'guard':str(G),'records':records,'common':str(common),'common_mod':list(map(int,modular.coeffs())),
                             'hit_degree':hit.degree(),'hit_mod':list(map(int,hit.coeffs())),'degree_preserved':modular.degree()==common.degrees()[1]}
    print('BOUNDARY_COMMON',label,'degree',common.degrees(),'hit_mod_degree',hit.degree(),'seconds',time.time()-start,flush=True)
    blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000;(base/'resume_generic_coord_E0guards.json.gz').write_bytes(blob)
out['covered_mod_degree']=covered.degree();out['uncovered_mod']=list(map(int,(old//old.gcd(covered)).coeffs()));out['seconds']=time.time()-start
blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000;(base/'resume_generic_coord_E0guards.json.gz').write_bytes(blob)
print('COVERED',covered.degree(),'of',old.degree(),'uncovered',(old//old.gcd(covered)).degree(),'seconds',time.time()-start,flush=True)
