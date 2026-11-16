"""Exact eta^4=1 exceptional w=0,1 charts for modes3,4.

Only x!=0 is inverted. w=1 fixes pressure and keeps c2c free. w=0
keeps pressure and the entire lower-profile kernel; no combined-profile
pivot is divided out. Outputs retain both second-geometry variables.
"""
import argparse,json,math,time
from pathlib import Path
import sympy as s
from guarded_algebra import Algebra
ap=argparse.ArgumentParser();ap.add_argument('mode',type=int,choices=[2,3,4]);ap.add_argument('w',type=int,choices=[0,1]);a=ap.parse_args()
start=time.time();base=f'swarm/X30/runs/resume_modes_eta1_n{a.mode}_w{a.w}'
source=f'swarm/X30/runs/scope_eta_mode{a.mode}_e2.json';data=json.loads(Path(source).read_text());loc={v:s.Symbol(v) for v in data['variables']}
names=['K2','T','q','x'] if a.w else ['K2','T','K','p','x'];A=Algebra(names,['x'])
env={v:A.from_expr(v) for v in A.symbols};env[loc['y']]=A.constant(1);env[loc['w']]=A.constant(a.w)
E={k:[] for k in (2,3,4)};quadratic=[]
for rec in data['equations']:
    f=s.sympify(rec['equation'],locals=loc).subs({loc['y']:1,loc['w']:a.w})
    if rec['key'][3]<2:E[rec['order']].append((rec,f))
    else:quadratic.append((rec,f))
compat=[];pivots={}
def ev(f):return A.evaluate(f,sorted(f.free_symbols,key=str),env)
def save_rat(q):return {'numerator':str(q.num),'denominator_powers':list(q.den)}
def solve(order,unknown_names,ids):
    us=s.symbols(unknown_names);rr=[f for _,f in E[order]]
    mat,b=s.linear_eq_to_matrix(rr,us);pivot=mat[ids,:];det=s.factor(pivot.det(method='domain-ge'));A.from_expr(1/det)
    inv=pivot.inv(method='DM');rhs=[ev(b[i]) for i in ids]
    for j,v in enumerate(us):
        total=A.constant(0)
        for k in range(len(ids)):total+=A.from_expr(inv[j,k])*rhs[k]
        env[v]=total.normalize()
    for i,f in enumerate(rr):
        q=ev(f)
        if i in ids:assert not q.num,(order,i)
        elif q.num:compat.append(({'kind':'first','order':order,'key':E[order][i][0]['key']},q))
    pivots[str(order)]={'rows':ids,'variables':unknown_names.split(),'determinant':str(det)}
    print('ORDER',order,'PIVOT',det,'SECONDS',time.time()-start,flush=True)
if a.w:
    mat,b=s.linear_eq_to_matrix([f for _,f in E[2]],s.symbols('c20 c2c'));left=mat.T.nullspace();assert len(left)==1
    pressure_eq=s.factor((left[0].T*b)[0]);ps=s.solve(pressure_eq,loc['p']);assert len(ps)==1
    env[loc['p']]=A.from_expr(ps[0]);env[loc['c2c']]=A.from_expr(s.Symbol('q'))
    c20=s.solve(E[2][0][1],loc['c20'])[0];env[loc['c20']]=A.from_expr(c20.subs({loc['p']:ps[0],loc['c2c']:s.Symbol('q')}))
    assert all(not ev(f).num for _,f in E[2])
    # A source row coefficient for c20 and the pressure compatibility
    # coefficient give global pivots; record both explicitly.
    pivots['2_special']={'pressure_equation':str(pressure_eq),'pressure':str(ps[0]),
                         'pressure_coefficient':str(s.diff(pressure_eq,loc['p'])),
                         'c20_coefficient':str(mat[0,0])}
    A.from_expr(1/s.diff(pressure_eq,loc['p']));A.from_expr(1/mat[0,0])
    solve(3,'c31 c33 J K',[0,1,2,3]);solve(4,'c40 c42 c44 Q',[0,1,2,3])
else:
    solve(2,'c20 c2c',[0,1]);solve(3,'c31 c33 J',[0,1,2]);solve(4,'c40 c42 c44 Q',[1,2,3,4])
assert len(compat)==(1 if a.w else 2)
polys=compat+[(dict(kind='quadratic',order=r['order'],key=r['key']),ev(f)) for r,f in quadratic]
def clean(f):
    if not f:return f
    while f:
        q,r=divmod(f,A.guards[0])
        if r:break
        f=q
    f*=math.lcm(*(int(c.q) for c in f.coeffs()));co=math.gcd(*(abs(int(c.p)) for c in f.coeffs()))
    if f.coeffs()[0]<0:co=-co
    return f/co
out={'source':source,'specialization':{'y':1,'w':a.w},'mode':a.mode,'variables':['sat']+names,'guards':['x'],
     'pivots':pivots,'substitutions':{str(k):save_rat(v) for k,v in env.items()},
     'records':[{**r,**save_rat(q)} for r,q in polys],
     'equations':[str(clean(q.num)) for _,q in polys]+['sat*x-1'],
     'evidence':'exact equivalent retained system with sole x!=0 guard; no solve asserted','seconds':time.time()-start}
for suffix,body in (('.json',json.dumps(out,indent=2)+'\n'),('.ms',','.join(out['variables'])+'\n0\n'+',\n'.join(out['equations'])+'\n')):
    assert len(body.encode())<1900000;Path(base+suffix).write_text(body)
print('EXCEPTIONAL ETA1 EXPORT PASS',a.mode,a.w,'equations',len(out['equations']),'seconds',time.time()-start,flush=True)
