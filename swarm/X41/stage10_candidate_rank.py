# Last updated 2026-11-22 22:32 by X41 (Codex), structural assistant
"""Whole candidate nine-point fibre: original constant rows and TE unit witness."""
import gzip,json,time,subprocess,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering,nmod_poly
from affine_reduce import parse
from finite_residue import FiniteResidue
H=Path(__file__).resolve().parent;start=time.time();p=65521
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
src=load('scaled_offsets_full10.json.gz');back=load('stage10_background_probe.json.gz')
old=fmpq_mpoly_ctx.get(src['names'],ordering=Ordering.lex)
two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex)
c=fmpq_mpoly_ctx.get(back['names'],ordering=Ordering.lex)
constants=[];generic_constants={}
for i,row in enumerate(src['rows']):
    f=parse(row['polynomial'],old,src['names']);dd={}
    for m,co in f.to_dict().items():
        if any(m[:3]):continue
        dd[m[3:5]]=dd.get(m[3:5],0)+co*6**m[5]
    q=two.from_dict(dd)
    if q:
        constants.append((i,q))
        generic_constants[i]=c.from_dict({m[3:]:co for m,co in f.to_dict().items() if not any(m[:3])})
print('CONSTANTS',[(i,len(q),q.degrees()) for i,q in constants],flush=True)
projection=None;resultants=[]
for (i,f),(j,g) in itertools.combinations(constants,2):
    q=f.resultant(g,'B')
    if not q:continue
    projection=q if projection is None else projection.gcd(q)
    resultants.append({'indices':[i,j],'resultant':str(q)})
    print('PROJECT',i,j,'degree',projection.degrees()[0],flush=True)
    if projection.degrees()[0]==9:break
assert projection is not None and projection.degrees()==(9,0)
dummy=FiniteResidue(nmod_poly([1,1],p),p);vv=[0]*10
for m,co in projection.to_dict().items():vv[m[0]]=co
W=dummy.poly(vv);W=W*pow(int(W[9]),-1,p);assert W.degree()==9 and W.gcd(W.derivative())==1
F=FiniteResidue(W,p)
def coeffB(f):
    out=[]
    for k in range(max(f.degrees()[1],-1)+1):
        dd={m[0]:co for m,co in f.to_dict().items() if m[1]==k};v=[0]*(max(dd,default=-1)+1)
        for j,co in dd.items():v[j]=co
        out.append(F.red(F.poly(v)))
    return F.trim(out)
bg=[]
for i,f in constants:bg=F.gcd(bg,coeffB(f),'constant original '+str(i))
assert len(bg)==2;B0=-bg[0]
def evalB(f):
    ans=F.zero
    for q in reversed(coeffB(f)):ans=F.red(ans*B0+q)
    return ans
assert all(not evalB(f) for _,f in constants)
factors={}
for name in ['T','E']:
    f=parse(back['polynomials'][name],c,back['names']);dd={}
    for m,co in f.to_dict().items():dd[m[:2]]=dd.get(m[:2],0)+co*6**m[2]
    sf=two.from_dict(dd);v=evalB(sf);iv=F.inv(v)
    factors[name]={'source':str(sf),'value':F.serial(v),'inverse':F.serial(iv)}
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
 'prime':p,'r':6,'z':1,'constants':[{'index':i,'polynomial':str(f)} for i,f in constants],
 'projection_resultants':resultants,'projection':str(projection),'W':F.serial(W),'B0':F.serial(B0),
 'factors':factors,'units':F.units,'traces':F.traces,'p_unit_denominators':F.denominators,
 'status':'PASS: all original constant equations vanish on the entire reduced degree9 fibre; both T and E are units'}
f,g=generic_constants[4],generic_constants[14]
res=f.resultant(g,'B');assert res.degrees()[:2]==(9,0)
lc=c.from_dict({(0,0,m[2],m[3]):co for m,co in res.to_dict().items() if m[0]==9})
fb=c.from_dict({(m[0],0,m[2],m[3]):co for m,co in f.to_dict().items() if m[1]==f.degrees()[1]})
assert fb.degrees()[:2]==(0,0)
def paramunit(q):
    v=sum(dummy.scalar(co)*pow(6,int(m[2]),p) for m,co in q.to_dict().items())%p
    assert v;return v
out['generic_finite_cover']={'indices':[4,14],'first':str(f),'second':str(g),
 'resultant':str(res),'resultant_A_leading':str(lc),'resultant_A_leading_modp':paramunit(lc),
 'first_B_leading':str(fb),'first_B_leading_modp':paramunit(fb)}
for q in generic_constants.values():
    for co in q.to_dict().values():dummy.scalar(co)
packed=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(packed)<1900000
(H/'runs/stage10_candidate_rank.json.gz').write_bytes(packed)
print(out['status'],'seconds',round(time.time()-start,3),flush=True)
