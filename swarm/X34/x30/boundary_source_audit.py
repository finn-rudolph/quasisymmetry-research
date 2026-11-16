"""Independent source audit of eta^4=1,w=0 or1 mode3/4 exports."""
import argparse,json,time
from pathlib import Path
import sympy as s
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('mode',type=int,choices=[2,3,4]);ap.add_argument('w',type=int,choices=[0,1]);a=ap.parse_args()
start=time.time();base=f'swarm/X34/x30/runs/resume_modes_eta1_n{a.mode}_w{a.w}'
d=json.loads(Path(base+'.json').read_text());src=json.loads(Path(d['source']).read_text());assert d['guards']==['x'] and d['specialization']=={'y':1,'w':a.w}
C=fmpq_mpoly_ctx.get(d['variables'][1:],ordering='degrevlex');x=C.gens()[-1];one=C.constant(1);zero=C.constant(0)
S=fmpq_mpoly_ctx.get(src['variables'],ordering='degrevlex');env={}
for v,r in d['substitutions'].items():
    assert len(r['denominator_powers'])==1 and r['denominator_powers'][0]>=0
    env[v]=(fmpq_mpoly(r['numerator'],C),x**r['denominator_powers'][0])
env['sat']=(zero,one);assert env['y']==(one,one) and env['w']==(C.constant(a.w),one)
powers={}
def ev(f):
    summands=[];common=one
    for mon,co in f.to_dict().items():
        nn=one;dd=one
        for v,e in zip(src['variables'],mon):
            if not e:continue
            if (v,e) not in powers:
                n0,d0=env[v];powers[v,e]=(n0**e,d0**e)
            n0,d0=powers[v,e];nn*=n0;dd*=d0
        common*=dd/common.gcd(dd);summands.append((nn,dd,co))
    total=zero
    for nn,dd,co in summands:
        q,r=divmod(common,dd);assert not r;total+=co*nn*q
    return total,common

def strip(f):
    assert f
    while f:
        q,r=divmod(f,x)
        if r:return f
        f=q
records={(r['order'],tuple(r['key'])):(i,r) for i,r in enumerate(d['records'])}
first={n:[] for n in (2,3,4)};loc={v:s.Symbol(v) for v in src['variables']};counts=[0,0]
for rec in src['equations']:
    f=fmpq_mpoly(rec['equation'].replace('**','^'),S);nn,dd=ev(f);key=rec['order'],tuple(rec['key'])
    if rec['key'][3]<2:
        first[rec['order']].append(s.sympify(rec['equation'],locals=loc).subs({loc['y']:1,loc['w']:a.w}));counts[0]+=1
    else:counts[1]+=1
    if key not in records:assert not nn,key
    else:
        i,r=records[key];qn=fmpq_mpoly(r['numerator'],C);qd=x**r['denominator_powers'][0]
        assert nn*qd==dd*qn,key
        out=fmpq_mpoly(d['equations'][i],C)
        if not qn:assert not out
        else:
            aa,bb=strip(qn),strip(out);co=aa.leading_coefficient()/bb.leading_coefficient();assert aa==co*bb
assert counts==[11,6]
for order in (2,3,4):
    if str(order) not in d['pivots']:continue
    pr=d['pivots'][str(order)];matrix,_=s.linear_eq_to_matrix(first[order],[loc[v] for v in pr['variables']])
    det=s.factor(matrix[pr['rows'],:].det(method='domain-ge'));assert s.expand(det-s.sympify(pr['determinant']))==0
    fp=fmpq_mpoly(str(s.expand(det)).replace('**','^'),C);assert strip(fp).total_degree()==0
if a.w:
    pr=d['pivots']['2_special'];A,b=s.linear_eq_to_matrix(first[2],s.symbols('c20 c2c'));ell=A.T.nullspace();assert len(ell)==1
    comp=s.factor((ell[0].T*b)[0]);assert s.cancel(comp-s.sympify(pr['pressure_equation']))==0
    pp=s.sympify(pr['pressure']);assert s.cancel(comp.subs(loc['p'],pp))==0
    assert s.cancel(s.diff(comp,loc['p'])-s.sympify(pr['pressure_coefficient']))==0
    assert s.cancel(A[0,0]-s.sympify(pr['c20_coefficient']))==0
    for determinant in (s.diff(comp,loc['p']),A[0,0]):
        nn,dd=s.fraction(s.cancel(determinant))
        for f in (nn,dd):assert strip(fmpq_mpoly(str(s.expand(f)).replace('**','^'),C)).total_degree()==0
Full=fmpq_mpoly_ctx.get(d['variables'],ordering='degrevlex');assert fmpq_mpoly(d['equations'][-1],Full)==Full.gens()[0]*Full.gens()[-1]-1
ms=Path(base+'.ms').read_text().splitlines();assert ms[:2]==[','.join(d['variables']),'0']
assert [f.strip() for f in '\n'.join(ms[2:]).split(',')]==d['equations']
assert all('(' not in f and ')' not in f for f in d['equations'])
result={'verified':True,'mode':a.mode,'w':a.w,'source_rows':17,'guard':'x!=0 only','seconds':time.time()-start}
Path(base+'_audit.json').write_text(json.dumps(result,indent=2)+'\n');print('ETA1_EXCEPTIONAL_AUDIT_PASS',result,flush=True)
