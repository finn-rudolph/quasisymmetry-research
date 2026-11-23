# Last updated 2026-11-22 22:24 by X41 (Codex), structural assistant
"""Complete local finite-cover audits for T branches and E=R=S stage10 branch."""
import json,gzip,time,subprocess
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,Ordering,nmod_poly
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();p=65521;count=0
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
def scalar(q):
    global count
    q=Fraction(str(q));assert q.denominator%p;count+=1;return q.numerator%p*pow(q.denominator%p,-1,p)%p
def poly(v):return nmod_poly([scalar(q) for q in v],p)
def ser(q):return [int(v) for v in q.coeffs()]
d=load('stage10_background_probe.json.gz');co=load('stage10_leading_corank.json.gz');tp=load('stage10_tbranch_probe.json.gz');ef=load('stage10_ers_fibre.json.gz')
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex)
def univ(f):
    vv=[0]*(f.degrees()[0]+1)
    for m,a in f.to_dict().items():assert m[1]==0;vv[m[0]]=a
    return poly(vv)
def at(f):
    dd={}
    for m,a in f.to_dict().items():dd[m[:2]]=dd.get(m[:2],0)+a*6**m[2]
    return two.from_dict(dd)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'prime':p,'local_base':'Z[r,z]_(65521,r-6,z-1)'}
T=parse(d['polynomials']['T'],c,d['names']);ta=sum(scalar(a)*pow(6,m[2],p) for m,a in T.to_dict().items() if m[0]==1)%p;assert ta
out['T_A_leading_unit']=ta;out['T_cases']=[]
for a,b in [('J','L'),('R','S')]:
    pp,qq=[poly(tp['polynomials'][k]) for k in [a,b]]
    assert pp.degree()==tp['leading'][a]['generic_B_degree'];assert pp[pp.degree()]
    g,s,t=pp.xgcd(qq);assert g==1 and s*pp+t*qq==1
    out['T_cases'].append({'pair':[a,b],'B_cover_degree':pp.degree(),'leading':int(pp[pp.degree()]),'first':ser(pp),'second':ser(qq),'s':ser(s),'t':ser(t)})
pair=next(q for q in co['pairs'] if q['pair']==['E','S']);assert pair['corank_bound']==pair['special_degree']==43
Etop=parse(co['top_forms']['E'],c,d['names']);Stop=parse(co['top_forms']['S'],c,d['names']);gcdtop=parse(pair['top_gcd'],c,d['names']);assert gcdtop.degrees()[1]>=1
eq,er=divmod(Etop,gcdtop);sq,sr=divmod(Stop,gcdtop);assert not er and not sr
out['leading_corank_witness']={'common':str(gcdtop),'E_quotient':str(eq),'S_quotient':str(sq),'generic_A_bound':43}
R=[]
for k in ['S','R']:
    rec=next(q for q in d['pairs'] if q['pair']==['E',k]);f=univ(parse(rec['special_resultant'],two,['A','B']));R.append(f)
assert R[0].degree()==43 and R[0][43]
g,s,t=R[0].xgcd(R[1]);assert g==s*R[0]+t*R[1]
rad,rem=divmod(g,g.gcd(g.derivative()));assert not rem
rad=rad*pow(int(rad[rad.degree()]),-1,p);assert ser(rad)==ef['tree']['W']
out['ERS_projection']={'ES':ser(R[0]),'ER':ser(R[1]),'s':ser(s),'t':ser(t),'gcd':ser(g),'radical':ser(rad),'leading_unit':int(R[0][43])}
E=parse(d['polynomials']['E'],c,d['names']);lead=c.from_dict({(m[0],0,m[2],m[3]):a for m,a in E.to_dict().items() if m[1]==E.degrees()[1]});assert lead.degrees()[:2]==(0,0)
ev=sum(scalar(a)*pow(6,m[2],p) for m,a in lead.to_dict().items())%p;assert ev;out['E_B_leading_unit']=ev
for k,s in d['polynomials'].items():
    f=parse(s,c,d['names']);sf=at(f);assert f.degrees()[1]==sf.degrees()[1],k
    for a in f.to_dict().values():scalar(a)
out['p_integral_input_coefficients']=count;out['status']='PASS: all T covers and fibre unit identities; E/S corank degree43 attained with unit leading coefficient; full ER/ES geometric projection covered'
(H/'runs/stage10_remaining_models.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print(out['status'],'seconds',round(time.time()-start,3),flush=True)
