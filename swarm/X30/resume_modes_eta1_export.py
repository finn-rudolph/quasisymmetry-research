"""Exact eta^4=1 nonzero-curvature reduction for modes3,4.

Generic chart sole guard x*w*(w-1)!=0. First solve the audited scalar
blocks, then preserve all quadratic geometry ranks via h=T-w*K2 when its
first-row pivot is a unit. Every divided factor is checked explicitly.
Run only via swarm/sw run X30; parent grants the single heavy-job slot.
"""
import argparse,gzip,json,math,time
from pathlib import Path
import sympy as s
from flint import fmpq_mpoly_ctx,fmpq_mpoly
from guarded_algebra import Algebra
ap=argparse.ArgumentParser();ap.add_argument('mode',type=int,choices=[2,3,4]);a=ap.parse_args()
start=time.time();base=Path(f'swarm/X30/runs/resume_modes_eta1_n{a.mode}')
source=f'swarm/X30/runs/scope_eta_mode{a.mode}_e2.json';data=json.loads(Path(source).read_text())
loc={v:s.Symbol(v) for v in data['variables']};y=loc['y'];guards=['x','w','w-1']
names=['K2','T','p','w','x'];A=Algebra(names,guards);symbols=dict(zip(names,A.symbols))
env={v:A.from_expr(v) for v in A.symbols};env[y]=A.constant(1)
E={n:[] for n in (2,3,4)};quadratic=[]
for rec in data['equations']:
    f=s.Poly(s.sympify(rec['equation'],locals=loc),y).eval(1)
    if rec['key'][3]<2:E[rec['order']].append((rec,f))
    else:quadratic.append((rec,f))
assert [len(E[k]) for k in (2,3,4)]==[2,4,5] and len(quadratic)==6
pivots={};compat=[]
def evalpoly(f):
    return A.evaluate(f,sorted(f.free_symbols,key=str),env)
def ratrecord(q):return {'numerator':str(q.num),'denominator_powers':list(q.den)}
for order,unknown_names in ((2,'c20 c2c'),(3,'c31 c33 J K'),(4,'c40 c42 c44 Q')):
    unknowns=s.symbols(unknown_names);rr=[f for _,f in E[order]]
    mat,b=s.linear_eq_to_matrix(rr,unknowns);ids=list(range(len(unknowns)))
    pivot=mat[ids,:];det=s.factor(pivot.det(method='domain-ge'))
    # A denominator factor check of 1/det proves this pivot uses no
    # localization beyond x,w,w-1. A zero determinant fails immediately.
    A.from_expr(1/det)
    inv=pivot.inv(method='DM');rhs=[evalpoly(f) for f in b]
    for j,v in enumerate(unknowns):
        total=A.constant(0)
        for k,i in enumerate(ids):total+=A.from_expr(inv[j,k])*rhs[i]
        env[v]=total.normalize()
    for i,f in enumerate(rr):
        q=evalpoly(f)
        if i in ids:assert not q.num,(order,i)
        else:compat.append(({'kind':'first','order':order,'key':E[order][i][0]['key']},q))
    pivots[str(order)]={'rows':ids,'variables':unknown_names.split(),'determinant':str(det)}
    print('ORDER',order,'PIVOT',det,'seconds',time.time()-start,flush=True)
assert len(compat)==1
polys=compat+[(dict(kind='quadratic',order=rec['order'],key=rec['key']),evalpoly(f)) for rec,f in quadratic]
def clean(f,ctx,gg):
    if not f:return f
    for g in gg:
        while f:
            q,r=divmod(f,g)
            if r:break
            f=q
    den=math.lcm(*(int(c.q) for c in f.coeffs()));f*=den
    content=math.gcd(*(abs(int(c.p)) for c in f.coeffs()))
    if f.coeffs()[0]<0:content=-content
    return f/content
rows=[clean(q.num,A.ctx,A.guards) for _,q in polys]
raw={'source':source,'specialization':{'y':1},'mode':a.mode,'variables':['sat']+names,
     'guards':guards,'pivots':pivots,'substitutions':{str(v):ratrecord(q) for v,q in env.items()},
     'records':[{**rec,**ratrecord(q)} for rec,q in polys],'equations':[str(f) for f in rows],
     'source_first_rows':11,'source_quadratic_rows':6}
sat=s.Symbol('sat');guard=str(s.expand(sat*s.prod(s.sympify(g) for g in guards)-1)).replace('**','^')
raw['equations'].append(guard)
Path(str(base)+'_raw.json').write_text(json.dumps(raw,indent=2)+'\n')
Path(str(base)+'_raw.ms').write_text(','.join(raw['variables'])+'\n0\n'+',\n'.join(raw['equations'])+'\n')
# Preserve the first quadratic row even where a two-row coefficient
# minor vanishes. h=T-w*K2 is a global coordinate once L is a unit.
C=fmpq_mpoly_ctx.get(['h','p','w','x'],ordering='degrevlex');h,p,w,x=C.gens();cg=[x,w,w-1]
def split(f):
    parts=[{}, {}, {}]
    for m,c in f.to_dict().items():
        assert m[0]+m[1]<=1
        j=0 if m[0] else 1 if m[1] else 2
        parts[j][(0,)+m[2:]]=c
    return [C.from_dict(dd) for dd in parts]
f0a,f0b,F=split(rows[0]);assert not f0a and not f0b
matrix=[split(f) for f in rows[1:]]
a0,b0,c0=matrix[0];L=a0+w*b0
unit=clean(L,C,cg);assert unit and unit.total_degree()==0,('new geometry pivot divisor',str(L))
print('GLOBAL GEOMETRY PIVOT',str(L),flush=True)
def pd(f):return int(max((m[1] for m in f.monoms()),default=-1))
def pc(f,k):return C.from_dict({(m[0],0,m[2],m[3]):c for m,c in f.to_dict().items() if m[1]==k})
fd=pd(F);lc=pc(F,fd);lcu=clean(lc,C,cg);isunit=lcu and lcu.total_degree()==0
print('PRESSURE DEGREE',fd,'LEADING',str(lc),'UNIT',bool(isunit),flush=True)
hrows=[clean(F,C,cg)];records=[]
for i,(aa,bb,cc) in enumerate(matrix[1:],1):
    alpha=aa+w*bb;original=clean((L*bb-alpha*b0)*h+L*cc-alpha*c0,C,cg)
    q=C.constant(0);r=original;k=0
    while isunit and r and pd(r)>=fd:
        degree=pd(r);leading=pc(r,degree)
        r=lc*r-leading*p**(degree-fd)*F;q=lc*q+leading*p**(degree-fd);k+=1
    assert lc**k*original==q*F+r
    reduced=clean(r,C,cg);hrows.append(reduced)
    records.append({'row':i,'raw':str(original),'pseudo_quotient':str(q),'pseudo_remainder':str(r),'pseudopower':k})
    print('HROW',i,'TERMS',len(reduced),'SECONDS',time.time()-start,flush=True)
model={'source':str(base)+'_raw.json','mode':a.mode,'variables':['sat','h','p','w','x'],
       'guards':guards,'matrix':[[str(f) for f in row] for row in matrix],
       'pivot':str(L),'F':str(F),'pressure_degree':fd,'pressure_leading':str(lc),
       'pressure_leading_unit':bool(isunit),'records':records,
       'equations':[str(f) for f in hrows]+[guard],
       'reconstruction':'h=T-w*K2; K2=-(B0*h+C0)/L; T=h+w*K2',
       'evidence':'exact equivalent reduction on x*w*(w-1)!=0; no solve asserted',
       'seconds':time.time()-start}
assert len(model['equations'])==7
for suffix,body in (('_h.json',json.dumps(model,indent=2)+'\n'),('_h.ms',','.join(model['variables'])+'\n0\n'+',\n'.join(model['equations'])+'\n')):
    assert len(body.encode())<1900000;Path(str(base)+suffix).write_text(body)
assert all('(' not in f and ')' not in f for f in model['equations'])
print('EXACT ETA1 MODE EXPORT PASS',a.mode,'seconds',time.time()-start,flush=True)
