"""Exact w=y-1 chart, with y=1 and y=3 explicitly excluded/handled elsewhere.

Uses parent guarded arithmetic; all own artifacts have scope_pivotchart prefix.
No solve is asserted. Obtain lane compute slot before running.
"""
import gzip,json,time
from pathlib import Path
import sympy as s
from guarded_algebra import Algebra

start=time.time();prefix='swarm/X30/runs/scope_pivotchart'
d1=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text())
d2=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e2.json').read_text())
names=['x','y','p','K2','T'];guard_names=['x','y','y-1','y-3']
A=Algebra(names,guard_names);x,y,p,K2,T=A.symbols
variables=s.symbols(' '.join(d1['variables']));loc=dict(zip(d1['variables'],variables));w=loc['w']
sub={loc[v]:A.from_expr(s.Symbol(v)) for v in names}
sub[w]=A.from_expr(y-1);sub[loc['sat']]=A.constant(0)
expr={n:[s.sympify(rec['equation'],locals=loc) for rec in d1['equations'] if rec['order']==n] for n in [2,3,4]}
compat=[];determinants={}

def export_rational(v):return {'numerator':str(v.num),'denominator_powers':list(v.den)}
def save(stage):
    record={'variables':names,'guards':guard_names,'substitutions':{str(k):export_rational(v) for k,v in sub.items()},
       'compatibilities':[export_rational(v) for v in compat], 'determinants':determinants,'seconds':time.time()-start}
    blob=gzip.compress(json.dumps(record,separators=(',',':')).encode(),mtime=0);assert len(blob)<2_000_000
    Path(prefix+'_stage%d.json.gz'%stage).write_bytes(blob)

for n,unknown_names,rows in [(2,['c20','c2c'],[0,1]),(3,['c31','c33','J','K'],[0,1,2,3]),
                            (4,['c40','c42','c44','Q'],[1,2,3,4])]:
    unknowns=[loc[v] for v in unknown_names]
    mat,_=s.linear_eq_to_matrix(expr[n],unknowns)
    mat=mat.subs(w,y-1);pivot=mat[rows,:]
    det=s.factor(pivot.det(method='domain-ge'));determinants[str(n)]=str(det)
    print('block',n,'determinant',det,flush=True)
    inverse=pivot.inv(method='DM')
    inv=[[A.from_expr(inverse[i,j]) for j in range(len(rows))] for i in range(len(rows))]
    zeros={**sub,**{v:A.constant(0) for v in unknowns}}
    rhs=[-A.evaluate(expr[n][i],variables,zeros) for i in rows]
    for i,u in enumerate(unknowns):
        value=A.constant(0)
        for j in range(len(rows)):value=value+inv[i][j]*rhs[j]
        sub[u]=value.normalize()
        print('solved',u,'terms',len(sub[u].num),'den',sub[u].den,flush=True)
    for i,e in enumerate(expr[n]):
        residual=A.evaluate(e,variables,sub)
        if i in rows:assert not residual.num,(n,i)
        elif residual.num:compat.append(residual)
    save(n)
    print('stage',n,'seconds',round(time.time()-start,3),flush=True)

quadratic=[]
for rec in d2['equations']:
    if (rec['key'][3],rec['key'][2])!=(2,2):continue
    e=s.sympify(rec['equation'],locals=loc)
    value=A.evaluate(e,variables,sub)
    quadratic.append(value)
    print('quadratic',rec['order'],rec['key'],'terms',len(value.num),'seconds',round(time.time()-start,3),flush=True)
assert len(compat)==1 and len(quadratic)==6
records=[];equations=[]
for v in compat+quadratic:
    numerator=v.integer_numerator();txt=str(numerator)
    equations.append(txt)
    ratio=v.num/numerator
    assert len(ratio)==1 and ratio.total_degree()==0
    records.append({'equation':txt,'rational_scale':str(ratio),'denominator_powers':list(v.den)})
sat=s.Symbol('sat');guard=s.expand(sat*x*y*(y-1)*(y-3)-1)
equations.append(str(guard).replace('**','^'))
assert all('(' not in e and ')' not in e for e in equations)
outvars=['sat','T','K2','p','y','x']
meta={'variables':outvars,'term_variables':names,'guard_factors':guard_names,'chart':'w=y-1',
      'equations':records,'guard':equations[-1],'seconds':time.time()-start}
blob=gzip.compress(json.dumps(meta,separators=(',',':')).encode(),mtime=0);assert len(blob)<2_000_000
Path(prefix+'_system.json.gz').write_bytes(blob)
ms=','.join(outvars)+'\n0\n'+',\n'.join(equations)+'\n';assert len(ms.encode())<2_000_000
Path(prefix+'_system.ms').write_text(ms)
Path(prefix+'_system.sing').write_text('ring r=0,('+','.join(outvars)+'),dp;\nideal I='+',\n'.join(equations)+';\n')
print('EXACT THIRD-CHART EXPORT PASS',len(ms),'bytes',time.time()-start,'seconds',flush=True)
