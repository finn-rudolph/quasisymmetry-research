"""Independent python-flint audit of exceptional Laurent substitutions/exports.

The producer uses SymPy polynomial rings. This checker instead represents a
Laurent polynomial as an ordinary FLINT polynomial times x^a*y^b, normalizes
only monomial factors, and re-evaluates every original retained equation.
"""
import argparse,gzip,json,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx

ap=argparse.ArgumentParser();ap.add_argument('divisor',type=int,choices=[1,2]);a=ap.parse_args()
start=time.time();prefix='swarm/X30/runs/scope_exception%d'%a.divisor
state=json.loads(gzip.decompress(Path(prefix+'_stage4.json.gz').read_bytes()))
out=json.loads(gzip.decompress(Path(prefix+'_system.json.gz').read_bytes()))
names=state['variables'];ctx=fmpq_mpoly_ctx.get(names,ordering='lex');size=len(names)
one=ctx.from_dict({(0,)*size:fmpq(1)});zero=ctx.from_dict({})
xs=ctx.from_dict({(1,)+(0,)*(size-1):fmpq(1)})
ys=ctx.from_dict({(0,1)+(0,)*(size-2):fmpq(1)})

class L:
    def __init__(self,poly,dx=0,dy=0):
        if not poly:self.p=zero;self.dx=self.dy=0;return
        mm=poly.monoms();ex=min(m[0] for m in mm);ey=min(m[1] for m in mm)
        self.p=ctx.from_dict({(m[0]-ex,m[1]-ey)+tuple(m[2:]):c for m,c in zip(mm,poly.coeffs())})
        self.dx=int(dx+ex);self.dy=int(dy+ey)
    def __add__(self,other):
        dx=min(self.dx,other.dx);dy=min(self.dy,other.dy)
        return L(self.p*xs**(self.dx-dx)*ys**(self.dy-dy)+other.p*xs**(other.dx-dx)*ys**(other.dy-dy),dx,dy)
    def __mul__(self,other):return L(self.p*other.p,self.dx+other.dx,self.dy+other.dy)
    def __pow__(self,k):return L(self.p**k,self.dx*k,self.dy*k)
    def __eq__(self,other):return self.dx==other.dx and self.dy==other.dy and self.p==other.p
    def __bool__(self):return bool(self.p)

def from_terms(terms,order='coefficient_first'):
    values=[(fmpq(str(c)),tuple(map(int,m))) for c,m in terms]
    if not values:return L(zero)
    dx=min(m[0] for c,m in values);dy=min(m[1] for c,m in values)
    poly=ctx.from_dict({(m[0]-dx,m[1]-dy)+m[2:]:c for c,m in values})
    return L(poly,dx,dy)

sub={name:from_terms(terms) for name,terms in state['substitutions'].items()}

def evaluate(rec,old):
    result=L(zero);cache={}
    for coefficient,mon in rec['terms']:
        term=L(one*fmpq(coefficient))
        for name,k in zip(old,mon):
            if not k:continue
            kk=(name,k)
            if kk not in cache:cache[kk]=sub[name]**k
            term=term*cache[kk]
        result=result+term
    return result

d1=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text())
d2=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e2.json').read_text())
old=d1['variables'];assert old==d2['variables']
residuals=[]
for n in [2,3,4]:
    rr=[rec for rec in d1['equations'] if rec['order']==n]
    for i,rec in enumerate(rr):
        val=evaluate(rec,old)
        expected_nonzero=((a.divisor==1 and n==4 and i==4) or
                          (a.divisor==2 and ((n==3 and i==3) or(n==4 and i==0))))
        if expected_nonzero:residuals.append(val)
        else:assert not val,('first-order selected equation fails',n,i)
print('independent first-order substitution PASS',flush=True)
for rec in d2['equations']:
    if (rec['key'][3],rec['key'][2])==(2,2):residuals.append(evaluate(rec,old))
assert len(residuals)==len(out['equations'])
for i,(actual,rec) in enumerate(zip(residuals,out['equations'])):
    poly=from_terms(rec['terms'])
    dx,dy=rec['scale']['removed_xy_powers']
    multiplier=L(one*fmpq(rec['scale']['rational_content']),dx,dy)
    assert actual==poly*multiplier,('export mismatch',i)
print('all',len(residuals),'exported equations independently reconstructed PASS',flush=True)
ms=Path(prefix+'_system.ms').read_text().splitlines()
assert ms[0]==','.join(out['variables']) and ms[1]=='0'
expected=',\n'.join([r['equation'] for r in out['equations']]+['sat*x*y-1'])+'\n'
assert '\n'.join(ms[2:])+'\n'==expected
assert '(' not in expected and ')' not in expected
print('expanded solver input and sole xy saturation PASS',flush=True)
print('D=0 remains included for divisor2',flush=True)
Path(prefix+'_audit.json').write_text(json.dumps({'passed':True,'divisor':a.divisor,
    'equations':len(residuals),'method':'independent FLINT Laurent substitution of original equations',
    'seconds':time.time()-start},indent=2))
print('elapsed',time.time()-start,flush=True)
