# Last updated 2026-11-22 22:48 by X41 (Codex), structural assistant
"""Explicit parameter polynomials making the generic stage10 background covers finite."""
import gzip,json,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time()
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
d=load('stage10_background_probe.json.gz');top=load('stage10_leading_corank.json.gz')
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=c.gens()
P={k:parse(s,c,names) for k,s in d['polynomials'].items()};T={k:parse(s,c,names) for k,s in top['top_forms'].items()}
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,'guards':{},'identities':{}}
def save():
    data=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(data)<1900000
    (H/'runs/stage10_parameter_leading.json.gz').write_bytes(data)
def add(k,q):
    assert q.degrees()[:2]==(0,0);u,fac=q.factor();check=c.constant(u)
    for f,e in fac:check*=f**e
    assert check==q
    out['guards'][k]={'polynomial':str(q),'unit':str(u),'factors':[[str(f),int(e)] for f,e in fac]}
    print(k,'terms',len(q),'factors',[(len(f),int(e),list(f.degrees()[2:])) for f,e in fac],
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    save();assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'light memory boundary'
add('T_A_leading',c.from_dict({(0,0,m[2],m[3]):co for m,co in P['T'].to_dict().items() if m[0]==1}))
z0=(2*r+6)/3
t0=sum((c.constant(co)*r**m[2]*z0**m[3] for m,co in P['T'].to_dict().items() if m[0]==0),c.constant(0))
assert t0==-(1515*r**3-6408*r**2+4484*r+144)/3
out['identities']['T_q0']={'z':'(2*r+6)/3','T_constant':str(t0),'necessary_r_cubic':'1515*r^3-6408*r^2+4484*r+144'}
add('E_B_leading',c.from_dict({(m[0],0,m[2],m[3]):co for m,co in P['E'].to_dict().items() if m[1]==4}))
add('EJ_A24',T['E'].resultant(T['J'],'B'))
l=B+c.constant(fmpq(2,3));EF,er=divmod(T['E'],l);SG,sr=divmod(T['S'],l);assert not er and not sr
def nextform(k):
    w=top['weights'][k]
    return c.from_dict({(0,m[1],m[2],m[3]):co for m,co in P[k].to_dict().items() if m[0]+2*m[1]==w-1})
E1,S1=nextform('E'),nextform('S')
def rootval(f):
    dd={}
    for m,co in f.to_dict().items():
        key=(0,0,m[2],m[3]);dd[key]=dd.get(key,0)+co*fmpq(-2,3)**int(m[1])
    return c.from_dict(dd)
lead=-EF.resultant(SG,'B')*(rootval(EF)*rootval(S1)-rootval(SG)*rootval(E1))
out['identities']['ES_first_order']={'common':str(l),'E0_quotient':str(EF),'S0_quotient':str(SG),
 'E1':str(E1),'S1':str(S1),'formula':'-Res_B(E0/(B+2/3),S0/(B+2/3))*(EF(-2/3)*S1(-2/3)-SG(-2/3)*E1(-2/3))'}
# Independent rational-fibre coefficient comparison checks sign and normalization.
sp=next(q for q in d['pairs'] if q['pair']==['E','S']);two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex)
fibre=parse(sp['special_resultant'],two,['A','B']);actual=sum(co for m,co in fibre.to_dict().items() if m[0]==43)
value=sum(co*6**int(m[2]) for m,co in lead.to_dict().items());assert value==actual
add('ES_A43',lead)
save();print('DONE',round(time.time()-start,3),flush=True)
