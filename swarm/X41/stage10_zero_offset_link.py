# Last updated 2026-11-22 23:12 by X41 (Codex), structural assistant
"""Exact global triangular link from original zero-offset rows to canonical F,G."""
import json,gzip,time,subprocess,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();p=H/'runs/scaled_offsets_full10.json.gz';source=json.loads(gzip.decompress(p.read_bytes()));qpath=H/'runs/quadratic_elimination.json';q=json.loads(qpath.read_text())
names=['A','B','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=c.gens();old=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex);raw=fmpq_mpoly_ctx.get(q['names'],ordering=Ordering.lex)
def weighted(s,weight):
    f=parse(s,raw,q['names']);out={}
    for m,co in f.to_dict().items():
        w=int(m[0]+m[1]+3*m[2]+5*m[3]);assert w<=weight and (weight-w)%2==0
        key=(m[2],m[3],m[1],(weight-w)//2);out[key]=out.get(key,0)+co
    return c.from_dict(out)
F,G=weighted(q['F'],11),weighted(q['G'],14);constants={}
for i,row in enumerate(source['rows']):
    f=parse(row['polynomial'],old,source['names']);co=c.from_dict({m[3:]:a for m,a in f.to_dict().items() if not any(m[:3])})
    if co:constants[i]=co
def abcoeff(f,a,b):return c.from_dict({(0,0,m[2],m[3]):v for m,v in f.to_dict().items() if m[:2]==(a,b)})
C4,C14=constants[4],constants[14];u,rem=divmod(C4,F);assert not rem and u.degrees()[:2]==(0,0)
bA=abcoeff(C14,3,1)/abcoeff(A*F,3,1);assert (not bA or bA.degrees()[:2]==(0,0)) and not abcoeff(G,3,1)
rest=C14-bA*A*F;a,rem=divmod(abcoeff(rest,4,0),abcoeff(G,4,0));assert not rem and a.degrees()[:2]==(0,0)
b0,rem=divmod(rest-a*G,F);assert not rem and (not b0 or b0.degrees()[:2]==(0,0))
assert C4==u*F and C14==a*G+(bA*A+b0)*F
other=[]
for i,f in constants.items():
    if i==14:continue
    v,rem=divmod(f,F);assert not rem;other.append({'index':i,'F_multiplier':str(v)})
units=[]
for name,v in [('row4_F',u),('row14_G',a)]:
    scalar,fac=v.factor();check=c.constant(scalar)
    for f,e in fac:check*=f**e;assert any(not divmod(f,b)[1] for b in [r,z,r+8,r+16,r-2,r-8])
    assert check==v;units.append({'name':name,'value':str(v),'scalar':str(scalar),'factors':[[str(f),int(e)] for f,e in fac]})
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,'source_hashes':{path.name:hashlib.sha256(path.read_bytes()).hexdigest() for path in [p,qpath]},
 'F_weight':11,'G_weight':14,'F_scaled':str(F),'G_scaled':str(G),'row4':str(C4),'row14':str(C14),
 'identities':{'row4_F_multiplier':str(u),'row14_G_multiplier':str(a),'row14_F_multiplier':str(bA*A+b0)},'other_constant_rows':other,'unit_factors':units,
 'status':'PASS: all original constant equations generate exactly (F_scaled,G_scaled) after old parameter guards; explicit triangular identity'}
payload=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(payload)<1900000
(H/'runs/stage10_zero_offset_link.json.gz').write_bytes(payload);print(out['status'],'seconds',round(time.time()-start,3),flush=True)
