"""Exact mod-p removal of the separately excluded y=1 component from minors."""
import gzip,hashlib,json,time
from pathlib import Path
from flint import fmpz_mod_mpoly_ctx,fmpz_mod_mpoly
start=time.time();b=Path('swarm/X30/runs');p=32003
path=b/'resume_generic_minors_p32003.ms';text=path.read_text();lines=text.splitlines();assert lines[:2]==['sat,w,x,y','32003']
C=fmpz_mod_mpoly_ctx.get(['sat','w','x','y'],p,ordering='lex');sat,w,x,y=C.gens()
old=[fmpz_mod_mpoly(s.strip(),C) for s in '\n'.join(lines[2:]).split(',')];assert len(old)==6
g=x*y*(2*y-1-w)*(2*y-2-w)*(y-1-w)*(x*(y-1)*(3*y-2*w)-y)*(y-1-3*w)
assert old[-1]==sat*g-1
polys=[];records=[]
for i,f in enumerate(old[:-1]):
    h=f;k=0
    while h:
        q,r=divmod(h,y-1)
        if r:break
        h=q;k+=1
    assert h and h*(y-1)**k==f
    polys.append(h);rec={'row':i,'removed_y_minus_one':k,'old_terms':len(f),'terms':len(h),'old_total_degree':int(f.total_degree()),'total_degree':int(h.total_degree())};records.append(rec)
    print('MINOR_Y1',rec,flush=True)
polys.append(sat*g*(y-1)-1)
new='sat,w,x,y\n32003\n'+',\n'.join(map(str,polys))+'\n';assert len(new)<1900000
(b/'resume_generic_coord_minors_y1_p32003.ms').write_text(new)
out={'source':str(path),'source_sha256':hashlib.sha256(text.encode()).hexdigest(),'prime':p,'rows':records,
     'all_original_minors_vanish_identically_at_y1':all(r['removed_y_minus_one']>0 for r in records),
     'guard':'old gE times y-1','bytes':len(new),'seconds':time.time()-start,
     'scope':'Necessary determinant model restricted to y!=1; no Q factor or ideal emptiness claim'}
special=[];common=None
for f in old[:-1]:
    terms={}
    for m,c in zip(f.monoms(),f.coeffs()):
        mon=tuple(m[:3])+(0,);terms[mon]=(terms.get(mon,0)+int(c))%p
    z=C.from_dict(terms);removed=[]
    for unit in [x,w,w-1]:
        k=0
        while z:
            q,r=divmod(z,unit)
            if r:break
            z=q;k+=1
        removed.append(k)
    assert z
    common=z if common is None else common.gcd(z)
    special.append({'removed_x_w_wminus1':removed,'remaining_degrees':list(map(int,z.degrees())),'terms':len(z),'common_gcd_degrees':list(map(int,common.degrees()))})
out['specialized_y1_rows']=special;out['specialized_y1_guard_stripped_gcd']=str(common)
print('SPECIALIZED_Y1_GCD',str(common),'degrees',common.degrees(),flush=True)
(b/'resume_generic_coord_minors_y1_p32003.json').write_text(json.dumps(out,indent=2))
print('EXPORTED_MINOR_Y1',out['bytes'],'all_y1_component',out['all_original_minors_vanish_identically_at_y1'],'seconds',out['seconds'],flush=True)
