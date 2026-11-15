"""Five-variable all-eta torsion-only quadratic system, only xy guard.

Every first-order scalar datum is reconstructed uniquely. Uses exact
guarded arithmetic; obtain lane compute slot before running.
"""
import gzip,json,time
from pathlib import Path
import sympy as s
from guarded_algebra import Algebra
start=time.time();prefix='swarm/X30/runs/scope_torsion_reduced'
source='swarm/X30/runs/scope_torsion_all_eta_system.json'
d=json.loads(Path(source).read_text());structure=json.loads(Path('swarm/X30/runs/scope_torsion_all_eta_structure.json').read_text())
names=['x','y','K2','T'];A=Algebra(names,['x','y']);x,y,K2,T=A.symbols
variables=s.symbols(' '.join(d['variables']));loc=dict(zip(d['variables'],variables))
sub={loc[v]:A.from_expr(s.Symbol(v)) for v in names};sub[loc['sat']]=A.constant(0)
pressure=s.sympify(structure['pressure_solutions'][0]);sub[loc['p']]=A.from_expr(pressure)
expr={n:[s.sympify(rec['equation'].replace('^','**'),locals=loc) for rec in d['equations']
          if rec['source_order']==n and rec['source_key'][3]<2] for n in [2,3,4]}
determinants={}
def export_rat(v):return {'numerator':str(v.num),'denominator_powers':list(v.den)}
def save(stage):
    state={'variables':names,'guards':['x','y'],'source':source,
           'substitutions':{str(k):export_rat(v) for k,v in sub.items()},'determinants':determinants,'seconds':time.time()-start}
    blob=gzip.compress(json.dumps(state,separators=(',',':')).encode(),mtime=0);assert len(blob)<2_000_000
    Path(prefix+'_stage%d.json.gz'%stage).write_bytes(blob)
def linear_solve(mat,rhs):
    inv=mat.inv(method='DM');result=[]
    for i in range(mat.rows):
        total=A.constant(0)
        for j in range(mat.cols):total=total+A.from_expr(inv[i,j])*rhs[j]
        result.append(total.normalize())
    return result

v2=s.symbols('c20 c2c');M2,_=s.linear_eq_to_matrix(expr[2],v2)
rhs=[-A.evaluate(e,variables,{**sub,**{v:A.constant(0) for v in v2}}) for e in expr[2]]
determinants['2']=str(s.factor(M2.det()));values=linear_solve(M2,rhs)
sub.update(dict(zip(v2,values)))
assert all(not A.evaluate(e,variables,sub).num for e in expr[2]);save(2)
print('order2 solved',determinants['2'],time.time()-start,flush=True)

v3=s.symbols('c31 c33 J K');M3,_=s.linear_eq_to_matrix(expr[3],v3)
rows=[0,2,3];pivot=M3[rows,[0,1,2]];kernel=M3.nullspace()[0]
determinants['3_pivot']=str(s.factor(pivot.det()));sub[loc['K']]=A.constant(0)
rhs=[-A.evaluate(expr[3][i],variables,{**sub,**{v:A.constant(0) for v in v3[:3]}}) for i in rows]
particular=linear_solve(pivot,rhs);sub.update(dict(zip(v3[:3],particular)))
assert all(not A.evaluate(e,variables,sub).num for e in expr[3])
save(3);print('order3 particular solved',determinants['3_pivot'],time.time()-start,flush=True)

v4=s.symbols('c40 c42 c44 Q');M4,_=s.linear_eq_to_matrix(expr[4],v4)
sym_lower={loc['p']:pressure,**{v:sub[v].expression() for v in v2}}
extra=s.Matrix([sum(s.diff(e,v)*kernel[i] for i,v in enumerate(v3)) for e in expr[4]])
extra=extra.applyfunc(lambda e:s.cancel(e.subs(sym_lower,simultaneous=True)))
M5=M4.row_join(extra);determinants['4_combined']=str(s.factor(M5.det(method='domain-ge')))
print('combined determinant',determinants['4_combined'],flush=True)
rhs=[-A.evaluate(e,variables,{**sub,**{v:A.constant(0) for v in v4}}) for e in expr[4]]
values=linear_solve(M5,rhs);sub.update(dict(zip(v4,values[:4])));sub[loc['K']]=values[4]
for i,v in enumerate(v3[:3]):sub[v]=(particular[i]+A.from_expr(kernel[i])*values[4]).normalize()
for n in [2,3,4]:
    assert all(not A.evaluate(e,variables,sub).num for e in expr[n]),n
save(4);print('ALL ELEVEN FIRST-ORDER EQUATIONS IDENTICALLY ZERO',time.time()-start,flush=True)

records=[];equations=[]
for rec in d['equations']:
    if rec['source_key'][3]!=2:continue
    value=A.evaluate(s.sympify(rec['equation'].replace('^','**'),locals=loc),variables,sub)
    numerator=value.integer_numerator();ratio=value.num/numerator
    assert len(ratio)==1 and ratio.total_degree()==0
    text=str(numerator);equations.append(text)
    records.append({'equation':text,'rational_scale':str(ratio),'denominator_powers':list(value.den),
                    'source_order':rec['source_order'],'source_key':rec['source_key']})
    print('quadratic',rec['source_order'],rec['source_key'],'terms',len(numerator),'seconds',time.time()-start,flush=True)
assert len(equations)==6;equations.append('sat*x*y-1')
outvars=['sat','T','K2','y','x'];meta={'variables':outvars,'term_variables':names,'guards':['x','y'],
    'source':source,'equations':records,'guard':equations[-1],'seconds':time.time()-start}
blob=gzip.compress(json.dumps(meta,separators=(',',':')).encode(),mtime=0);assert len(blob)<2_000_000
Path(prefix+'_system.json.gz').write_bytes(blob)
ms=','.join(outvars)+'\n0\n'+',\n'.join(equations)+'\n';assert len(ms.encode())<2_000_000
Path(prefix+'_system.ms').write_text(ms)
Path(prefix+'_system.sing').write_text('ring r=0,('+','.join(outvars)+'),dp;\nideal I='+',\n'.join(equations)+';\n')
print('EXACT REDUCED TORSION-ONLY EXPORT PASS',len(ms),'bytes',time.time()-start,'seconds',flush=True)
