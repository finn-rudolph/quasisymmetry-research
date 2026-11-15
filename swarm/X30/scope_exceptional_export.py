"""Guard-complete exceptional systems via sparse Laurent elimination.

CLI: scope_exceptional_export.py {1,2}
divisor1: w=2y-1, variables x,y,q,K2,T; q=c20+3c2c.
divisor2: w=2y-2, variables x,y,p,K,K2,T; never divides by D.
All denominators removed are powers of x,y and nonzero rational constants.
Heavy slot must be assigned before running. All writes stay in X30.
"""
import argparse,gzip,json,math,time
from pathlib import Path
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

ap=argparse.ArgumentParser();ap.add_argument('divisor',type=int,choices=[1,2]);ap.add_argument('--stop-after',type=int,choices=[2,3,4],default=4);a=ap.parse_args()
start=time.time();prefix=Path('swarm/X30/runs/scope_exception%d'%a.divisor)
d1=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text())
d2=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e2.json').read_text())
old=d1['variables'];assert old==d2['variables']
names=('x y q K2 T'.split() if a.divisor==1 else 'x y p K K2 T'.split())
R,*gens=ring(','.join(names),QQ);rg=dict(zip(names,gens));sg={v:s.Symbol(v) for v in names}
x,y=rg['x'],rg['y'];sx,sy=s.symbols('x y');sw=s.Symbol('w')
ix=R.from_dict({(-1,)+(0,)*(len(names)-1):QQ.one})
iy=R.from_dict({(0,-1)+(0,)*(len(names)-2):QQ.one})
assert x*ix==1 and y*iy==1
sub={name:rg[name] for name in names if name in old};sub.update({'w':2*y-a.divisor,'sat':R.zero})
E={n:[rec for rec in d1['equations'] if rec['order']==n] for n in [2,3,4]}
sym={name:s.Symbol(name) for name in old}
symE={n:[s.sympify(rec['equation'],locals=sym).subs(sw,2*sy-a.divisor) for rec in E[n]] for n in E}
compat=[];dets={};pivots={}

def laurent(expr):
    """Convert a rational expression, rejecting every nonmonomial denominator."""
    num,den=s.fraction(s.cancel(expr));dp=s.Poly(den,*[sg[v] for v in names],domain=s.QQ)
    assert len(dp.terms())==1,('nonmonomial denominator',den)
    powers,dc=dp.terms()[0]
    assert all(e==0 for e in powers[2:]),('extra denominator',den)
    pp=s.Poly(num,*[sg[v] for v in names],domain=s.QQ)
    return R.from_dict({tuple(i-j for i,j in zip(mon,powers)):QQ.convert(co/dc) for mon,co in pp.terms()})

def evaluate(rec,extra=None):
    values=dict(sub)
    if extra:values.update(extra)
    powers={}
    out=R.zero
    for coefficient,mon in rec['terms']:
        factors=[];skip=False
        for name,power in zip(old,mon):
            if not power:continue
            assert name in values,('unmapped',name,rec['order'],rec['key'])
            val=values[name]
            if not val:skip=True;break
            key=(name,power)
            if key not in powers:powers[key]=val**power
            factors.append(powers[key])
        if skip:continue
        term=R(coefficient)
        for fac in sorted(factors,key=len):term*=fac
        out+=term
    return out

def sparse(poly):
    return [[str(c),list(mon)] for mon,c in sorted(poly.items(),reverse=True)]

def checkpoint(stage):
    data={'divisor':a.divisor,'variables':names,'substitutions':{k:sparse(v) for k,v in sub.items()},
          'compatibilities':[sparse(v) for v in compat], 'determinants':dets,'pivots':pivots,
          'seconds':time.time()-start,'stage':stage}
    blob=gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0)
    assert len(blob)<2_000_000
    Path(str(prefix)+'_stage%d.json.gz'%stage).write_bytes(blob)
    print('checkpoint',stage,'bytes',len(blob),'seconds',round(time.time()-start,3),flush=True)
    if stage==a.stop_after and stage<4:raise SystemExit(0)

def solve_block(n,unknowns,rows):
    A,_=s.linear_eq_to_matrix(symE[n],[s.Symbol(v) for v in unknowns])
    pivot=A[list(rows),:];det=s.factor(pivot.det(method='domain-ge'))
    dets[str(n)]=str(det);pivots[str(n)]=list(rows)
    print('block',n,'det',det,flush=True)
    inv=pivot.inv(method='DM')
    inv=[[laurent(inv[i,j]) for j in range(len(rows))] for i in range(len(rows))]
    rhs=[-evaluate(E[n][row],{u:R.zero for u in unknowns}) for row in rows]
    for i,u in enumerate(unknowns):
        sub[u]=sum((inv[i][j]*rhs[j] for j in range(len(rows))),R.zero)
        print('solved',u,'terms',len(sub[u]),flush=True)
    for i,rec in enumerate(E[n]):
        residual=evaluate(rec)
        if i in rows:assert not residual,('selected residual',n,i)
        elif residual:
            compat.append(residual)
            print('compatibility',n,i,'terms',len(residual),flush=True)
    checkpoint(n)

if a.divisor==1:
    q=rg['q']
    sub['p']=(2*x*y*y+(3*x*x-10*x+4)*y+8*x-3*x*x)*iy**2/2
    A,_=s.linear_eq_to_matrix(symE[2],s.symbols('c20 c2c'))
    b0=-evaluate(E[2][0],{'c20':R.zero,'c2c':R.zero})
    aa=laurent(A[0,0]);pivot=s.factor(A[0,1]-3*A[0,0])
    sub['c2c']=(b0-aa*q)*laurent(1/pivot)
    sub['c20']=q-3*sub['c2c']
    assert all(not evaluate(rec) for rec in E[2])
    dets['2_global_pivot']=str(pivot);checkpoint(2)
    solve_block(3,['c31','c33','J','K'],[0,1,2,3])
    solve_block(4,['c40','c42','c44','Q'],[0,1,2,3])
else:
    solve_block(2,['c20','c2c'],[0,1])
    solve_block(3,['c31','c33','J'],[0,1,2])
    solve_block(4,['c40','c42','c44','Q'],[1,2,3,4])

quadratic=[]
for rec in d2['equations']:
    if (rec['key'][3],rec['key'][2])!=(2,2):continue
    poly=evaluate(rec)
    assert all(mon[names.index('K2')]+mon[names.index('T')]<=1 for mon in poly)
    quadratic.append(poly)
    print('quadratic',rec['order'],rec['key'],'terms',len(poly),'seconds',round(time.time()-start,3),flush=True)
assert len(quadratic)==6
assert len(compat)==(1 if a.divisor==1 else 2)

def clear(poly):
    mins=[min(mon[i] for mon in poly) for i in range(2)]
    lcm=1
    for c in poly.values():lcm=s.ilcm(lcm,s.Rational(c).q)
    terms={tuple(e-mins[i] if i<2 else e for i,e in enumerate(mon)):int(c*lcm) for mon,c in poly.items()}
    common=math.gcd(*(abs(c) for c in terms.values()))
    if terms[max(terms)]<0:common=-common
    terms={mon:c//common for mon,c in terms.items()}
    assert all(all(v>=0 for v in mon) for mon in terms)
    return terms,{'removed_xy_powers':mins,'rational_content':str(s.Rational(common,lcm))}

def render(terms):
    chunks=[]
    for mon,c in sorted(terms.items(),reverse=True):
        factors=[name if exp==1 else name+'^'+str(exp) for name,exp in zip(names,mon) if exp]
        magnitude=abs(c)
        if magnitude!=1 or not factors:factors.insert(0,str(magnitude))
        chunks.append(('-' if c<0 else '+')+'*'.join(factors))
    return ''.join(chunks).lstrip('+')

records=[];equations=[]
for i,poly in enumerate(compat+quadratic):
    terms,scale=clear(poly);txt=render(terms);equations.append(txt)
    records.append({'kind':'compatibility' if i<len(compat) else 'quadratic', 'scale':scale,
                    'terms':[[co,list(mon)] for mon,co in sorted(terms.items(),reverse=True)],'equation':txt})
equations.append('sat*x*y-1')
variables=['sat']+list(reversed(names))
metadata={'variables':variables,'term_variables':names,'divisor':'w=2*y-%d'%a.divisor,
          'guard':'x*y != 0 only','compatibility_count':len(compat),'equations':records,
          'source':'scope_eta_mode2_e2.json','seconds':time.time()-start}
encoded=json.dumps(metadata,separators=(',',':')).encode()
blob=gzip.compress(encoded,mtime=0);assert len(blob)<2_000_000
Path(str(prefix)+'_system.json.gz').write_bytes(blob)
ms=','.join(variables)+'\n0\n'+',\n'.join(equations)+'\n';assert len(ms.encode())<2_000_000
Path(str(prefix)+'_system.ms').write_text(ms)
sing='ring r=0,('+','.join(variables)+'),dp;\nideal I=\n'+',\n'.join(equations)+';\n'
assert len(sing.encode())<2_000_000
Path(str(prefix)+'_system.sing').write_text(sing)
print('EXACT EXPORT PASS: only xy inversions; D=0 retained for divisor2',flush=True)
print('variables',variables,'equations',len(equations),'bytes',len(ms),'elapsed',time.time()-start,flush=True)
