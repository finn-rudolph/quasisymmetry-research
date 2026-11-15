"""Short modular certificate for the all-eta y=3,w=2 exceptional stratum."""
import gzip,json,pickle,time
from itertools import permutations
from pathlib import Path
import sympy as s
start=time.time()
d=json.loads(Path('swarm/X30/runs/scope_rankdrop.json').read_text())
x,y,w,nu,p,k2,T=s.symbols('x y w nu p k2 T')
R=s.sympify(d['R']);psol=s.sympify(d['pressure_formula'])
sub={s.Symbol(k):s.factor(s.sympify(v).subs(p,psol)) for k,v in d['substitutions'].items()}
sub.update({p:psol,y:s.Integer(3),w:s.Integer(2)})
source='swarm/X30/runs/audit_normalized_mode2_e2_n3.pkl.gz'
raw=pickle.load(gzip.open(source,'rb'))
prime=101
Rmod=s.Poly(R,x,modulus=prime).monic()
assert Rmod.degree()==12
def red(expr):
    num,den=s.fraction(s.cancel(expr))
    a=s.Poly(num,x,modulus=prime).rem(Rmod)
    b=s.Poly(den,x,modulus=prime).rem(Rmod)
    return (a*s.invert(b,Rmod)).rem(Rmod)
rows=[];rational_rows=[];labels=[]
for n,rr in raw['constraints']:
    for key,c in sorted(rr.items()):
        if (key[3],key[2])!=(2,2):continue
        if c.has(s.I):c=s.expand(c/s.I)
        num,den=s.fraction(s.cancel(c))
        # The source denominator is only a nonzero numerical coefficient
        # times y^a nu^b, so can be discarded on this stratum.
        pp=s.Poly(den,nu,y)
        assert len(pp.terms())==1
        pp=s.Poly(num,nu)
        least=min(m[0] for m,co in pp.terms())
        assert all((m[0]-least)%2==0 for m,co in pp.terms())
        norm=sum(co*x**((m[0]-least)//2) for m,co in pp.terms())
        norm=s.cancel(norm.subs(sub,simultaneous=True))
        entries=[s.diff(norm,k2),s.diff(norm,T),norm.subs({k2:0,T:0})]
        assert all(not e.has(k2,T) for e in entries)
        rows.append([red(e) for e in entries]);labels.append([n,list(key)])
        rational_rows.append([str(s.factor(e)) for e in entries])
        print('row',n,key,'elapsed',time.time()-start,flush=True)
assert len(rows)==3
det=s.Poly(0,x,modulus=prime)
for perm in permutations(range(3)):
    inv=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
    term=s.Poly((-1)**inv,x,modulus=prime)
    for i in range(3):term=(term*rows[i][perm[i]]).rem(Rmod)
    det=(det+term).rem(Rmod)
g=s.gcd(Rmod,det)
print('gcd R,det mod101',g.as_expr(),flush=True)
arrays=lambda f:[int(co)%prime for co in reversed(f.all_coeffs())]
output={'source':source,'prime':prime,'R':str(R),'pressure_formula':str(psol),
        'labels':labels,'rows':rational_rows,'R_mod_ascending':arrays(Rmod),
        'rows_mod_ascending':[[arrays(f) for f in row] for row in rows],
        'det_mod_ascending':arrays(det),'gcd_mod':str(g.as_expr())}
if g.degree()==0:
    inverse=s.invert(det,Rmod)
    assert (det*inverse).rem(Rmod).as_expr()==1
    output['inverse_mod_ascending']=arrays(inverse)
    print('PASS characteristic-zero nonvanishing at every branch via degree-preserving modular resultant',flush=True)
Path('swarm/X30/runs/scope_rankdrop_quadratic.json').write_text(json.dumps(output,indent=2))
print('elapsed',time.time()-start,flush=True)
