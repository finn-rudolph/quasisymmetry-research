"""Independent exact audit of the generic all-eta exported ideal.

No guarded_algebra imports. Rational substitution uses ordinary polynomial
numerators/denominators and polynomial gcds to form a common denominator.
Verify the raw-source normalization, all first-order rows, all six quadratic
rows, pivots, declared denominator factors, and final saturation equation.
"""
import argparse,gzip,json,pickle,time,math
from pathlib import Path
import sympy as s
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
ap=argparse.ArgumentParser();ap.add_argument('--max-order',type=int,default=4)
a=ap.parse_args();start=time.time()
source=json.load(open('swarm/X30/runs/scope_eta_mode2_e2.json'))
allloc={v:s.Symbol(v) for v in source['variables']}
model=json.load(open('swarm/X30/runs/normalized_mode2_generic.json'))
branch=pickle.load(gzip.open('swarm/X30/runs/normalized_mode2_branch_stage4.pkl.gz','rb'))
raw=dict(pickle.load(gzip.open(source['source'],'rb'))['constraints'])
names=model['variables'][1:];assert names==['K2','T','p','w','x','y']
symbols=s.symbols(' '.join(names));loc=dict(zip(names,symbols));K2,T,p,w,x,y=symbols
nu,k2=s.symbols('nu k2')
C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
def poly(expr):return fmpq_mpoly(str(s.expand(expr)).replace('**','^'),C)
one=C.constant(1);zero=C.constant(0)
guards=[poly(s.sympify(g,locals=loc)) for g in model['guards']]
def fraction(expr):
    nn,dd=s.fraction(expr);n,d=poly(nn),poly(dd)
    assert d
    lc=d.leading_coefficient();return n/lc,d/lc
env={v:fraction(f) for v,f in branch['sub'].items()}
env.update({v:(poly(v),one) for v in symbols})
def only_guard_factors(d):
    for g in guards:
        while d:
            quotient,remainder=divmod(d,g)
            if remainder:break
            d=quotient
    assert d.total_degree()==0 and d,'Unexpected denominator or pivot factor'
for n,d in env.values():only_guard_factors(d)

normalized=[]
for rec in source['equations']:
    order=rec['order'];key=tuple(rec['key'])
    f=s.sympify(rec['equation'],locals=allloc)
    if order>a.max_order:continue
    c=raw[order][key];nn,dd=s.fraction(s.cancel(c))
    assert s.expand(dd-s.sympify(rec['source_denominator']))==0
    assert rec['removed_eta_power']==0
    lift=s.expand(f.subs({x:nu**2,K2:k2},simultaneous=True)*
                  s.sympify(rec['rational_content'])*s.sympify(rec['phase'])*
                  nu**rec['removed_nu_power'])
    assert s.expand(lift-nn)==0,(order,key,'raw normalization')
    normalized.append((rec,f))
print('RAW_NORMALIZATION_PASS',len(normalized),'seconds',time.time()-start,flush=True)

power_cache={};den_cache={}
def power(v,e):
    key=(v,e)
    if key not in power_cache:
        nn,dd=env[v];power_cache[key]=(nn**e,dd**e)
    return power_cache[key]
def evaluate(f):
    vv=sorted(f.free_symbols,key=str)
    terms=s.Poly(f,*vv,domain=s.QQ).terms();work=[];common=one
    for mon,coeff in terms:
        nd=one;dd=one
        for v,e in zip(vv,mon):
            if e:
                vn,vd=power(v,e);nd*=vn;dd*=vd
        g=common.gcd(dd);common*=dd/g
        work.append((nd,dd,fmpq(int(coeff.p),int(coeff.q))))
    num=zero
    for nd,dd,co in work:
        qq,rr=divmod(common,dd);assert not rr
        num+=co*nd*qq
    return num,common

first={n:[] for n in (2,3,4)}
for rec,f in normalized:
    if (rec['key'][3],rec['key'][2]) in ((0,0),(1,1)):first[rec['order']].append(f)
unknowns={2:s.symbols('c20 c2c'),3:s.symbols('c31 c33 J K'),4:s.symbols('c40 c42 c44 Q')}
compat_iter=iter(branch['compat']);first_count=0
for order in (2,3,4):
    if order>a.max_order:continue
    ids=branch['pivots'][str(order)]
    A,_=s.linear_eq_to_matrix(first[order],unknowns[order])
    det=s.factor(A[list(ids),:].det(method='domain-ge'))
    assert s.cancel(det-branch['dets'][order])==0
    dn,dd=fraction(det);only_guard_factors(dn);only_guard_factors(dd)
    for i,f in enumerate(first[order]):
        nn,dd=evaluate(f)
        if i in ids:assert not nn,(order,i,'pivot equation')
        else:
            expected=next(compat_iter);en,ed=fraction(expected)
            assert nn*ed==en*dd,(order,i,'compatibility')
        first_count+=1
    print('FIRST_ORDER_PASS',order,'seconds',time.time()-start,flush=True)

checks=[]
def same_rational_up_to_constant(nn,dd,record,polynomial):
    recorded_den=one
    for g,e in zip(guards,record['den']):recorded_den*=g**e
    expected=fmpq_mpoly(polynomial,C)
    left=nn*recorded_den;right=dd*expected
    assert left and right
    ratio=left.leading_coefficient()/right.leading_coefficient()
    assert left==ratio*right,'Exported polynomial or recorded denominator differs'
    return str(ratio)
cn,cd=fraction(branch['compat'][0])
checks.append(same_rational_up_to_constant(cn,cd,model['records'][0],model['equations'][0]))
qrecords=[(rec,f) for rec,f in normalized if (rec['key'][3],rec['key'][2])==(2,2)]
for rec,f in qrecords:
    index=next(i for i,r in enumerate(model['records']) if r.get('kind')=='quadratic' and r['order']==rec['order'] and r['key']==rec['key'])
    assert all(m[0]+m[1]<=1 for m,c in s.Poly(f,K2,T).terms())
    nn,dd=evaluate(f)
    checks.append(same_rational_up_to_constant(nn,dd,model['records'][index],model['equations'][index]))
    print('QUADRATIC_PASS',rec['order'],rec['key'],'seconds',time.time()-start,flush=True)

sat=s.Symbol('sat')
guard=s.expand(sat*s.prod(s.sympify(g,locals=loc) for g in model['guards'])-1)
assert s.expand(s.sympify(model['equations'][-1].replace('^','**'))-guard)==0
ms=Path('swarm/X30/runs/normalized_mode2_generic.ms').read_text().splitlines()
assert ms[0]==','.join(model['variables']) and ms[1]=='0'
assert [v.strip() for v in '\n'.join(ms[2:]).split(',')]==model['equations']
assert all('(' not in f and ')' not in f for f in model['equations'])
out={'verified':True,'max_order':a.max_order,'first_order_rows':first_count,'quadratic_rows':len(qrecords),
     'source_normalization_rows':len(normalized),'export_proportionality_constants':checks,
     'method':'ordinary rational polynomial substitution, common denominators by polynomial gcd; no producer algebra imported',
     'seconds':time.time()-start}
Path('swarm/X35/source_audit/runs/audit_generic_n%d.json'%a.max_order).write_text(json.dumps(out,indent=2)+'\n')
print('COMPLETE',out,flush=True)
