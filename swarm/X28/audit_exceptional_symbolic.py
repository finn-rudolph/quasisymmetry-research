"""Independent audit of symbolic-nu P=2,z=nu exceptional exclusion."""
import pickle,itertools,sympy as s
from sympy.polys.matrices import DomainMatrix
z,c,k2,t2,nu,P=s.symbols('z b2c k2 t2 nu P')
data=pickle.load(open('swarm/X28/runs/circular_exceptional_symbolic2.pkl','rb'))
base=data['base'];extra=data['extra_minors'][0];F=s.Poly(base['F'],c,domain=s.QQ.frac_field(nu))
sub=base['sub'];first=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e1_n4.pkl','rb'))
quad=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n4.pkl','rb'))
special={z:nu,P:s.Integer(2)}
def real(e):
    out=s.expand(e/s.I if e.has(s.I) else e)
    assert not out.has(s.I)
    return out
def reduce(expr):
    return s.Poly(s.cancel(expr),c,domain=s.QQ.frac_field(nu)).rem(F).as_expr()
count=0
for n,rows in first['constraints']:
    for key,e in rows.items():
        if key[3] not in (0,1):continue
        value=s.cancel(real(e).subs(special).subs(sub,simultaneous=True))
        assert reduce(value)==0
        count+=1
print('All rational base/linear residues vanish modulo cubic:',count,flush=True)
assert s.factor(F.LC())==15552*nu**6
assert base['det3']==24*nu**2 and base['det4']==-s.Rational(18432,125)*nu**2
print('Cubic leading coefficient and linear elimination divisors are powers of nonzero nu',flush=True)

rebuilt=[];labels=[]
for n,rows in quad['constraints']:
    for key,e in sorted(rows.items()):
        if key[2:]!=(2,2):continue
        if n==4 and key!=extra['row']:continue
        value=s.cancel(real(e).subs(special).subs(sub,simultaneous=True))
        po=s.Poly(value,k2,t2)
        assert po.total_degree()<=1
        line=[s.factor(reduce(po.coeff_monomial(m))) for m in (k2,t2,1)]
        rebuilt.append(line);labels.append((n,key))
assert len(rebuilt)==4
for i in range(3):
    for col in range(3):assert reduce(rebuilt[i][col]-base['matrix'][i,col])==0
for col in range(3):assert reduce(rebuilt[3][col]-extra['matrix'][2,col])==0
print('All twelve matrix entries independently reassembled modulo cubic',flush=True)

resultants=[]
for which,indices,saved in [('first',[0,1,2],base),('second',[0,1,3],extra)]:
    M=s.Matrix([rebuilt[i] for i in indices])
    det=0
    for perm in itertools.permutations(range(3)):
        inv=sum(perm[a]>perm[b] for a in range(3) for b in range(a+1,3))
        det+=(-1)**inv*s.prod(M[i,perm[i]] for i in range(3))
    rem=s.factor(reduce(det))
    assert s.cancel(rem-saved['det_remainder'])==0
    N,den=s.fraction(rem)
    assert len(s.Poly(den,nu).terms())==1
    fc=s.Poly(F.as_expr(),c).all_coeffs();nc=s.Poly(N,c).all_coeffs()
    assert len(fc)==4 and len(nc)==3
    syl=s.Matrix([fc+[0],[0]+fc,nc+[0,0],[0]+nc+[0],[0,0]+nc])
    dm=DomainMatrix.from_Matrix(syl)
    res=dm.domain.to_sympy(dm.det())
    assert s.expand(res-saved['resultant'])==0
    r=s.Poly(res,nu)
    removed=0
    while r.eval(0)==0:
        r=r.exquo(s.Poly(nu,nu));removed+=1
    print(which,'Sylvester resultant reproduced; nu power',removed,'remaining degree',r.degree(),flush=True)
    resultants.append(r.primitive()[1])
assert s.gcd(*resultants).degree()==0
prime=101
r0=s.Poly(resultants[0].as_expr(),nu,modulus=prime)
r1=s.Poly(resultants[1].as_expr(),nu,modulus=prime)
assert r0.degree()==48 and r1.degree()==56
assert s.gcd(r0,r1).degree()==0
print('Independent QQ gcd=1 and mod101 gcd=1, degrees48/56 preserved',flush=True)
print('PASS: every nonzero-nu specialization on P=2,z=nu is quadratically obstructed under the stated beta branch.',flush=True)
