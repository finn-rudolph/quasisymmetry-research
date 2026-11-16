"""Independent exact-Q source, quadratic-norm resultant and boundary audit."""
import gzip,json,math,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpq_mpoly,fmpq_mpoly_ctx,nmod_poly
t=time.time();base=Path('swarm/X30/runs')
d=json.loads(gzip.decompress((base/'resume_generic_E0_l0_elimination.json.gz').read_bytes()))
bd=json.loads((base/'resume_generic_E0_l0_boundary.json').read_text())
C=fmpq_mpoly_ctx.get(('h','p','x','y'),ordering='lex');h,p,x,y=C.gens()
texts=''.join((base/'resume_generic_E0simple.ms').read_text().splitlines()[2:]).split(',')
raw=[fmpq_mpoly(s,C) for s in texts[:-1]];F=raw[0]
L=fmpq_mpoly(d['L'],C);Flin=fmpq_mpoly(d['Flinear'],C);unit=fmpq_mpoly(d['F2_over_L'],C)
assert F==unit*L*p*p+Flin
assert unit==36*y**4*(y-1)*(5*y-2)
guards=[fmpq_mpoly(s,C) for s in d['guards']]
def coef(f,idx,k):
    return C.from_dict({tuple(0 if i==idx else z for i,z in enumerate(m)):c
                       for m,c in f.to_dict().items() if m[idx]==k})
F1=coef(Flin,1,1);F0=coef(Flin,1,0)
def multiply_units(guards,powers,content):
    z=C.constant(fmpq(content))
    for g,k in zip(guards,powers):z*=g**k
    return z
def univ(f):
    dd={}
    for m,c in f.to_dict().items():
        assert m[:3]==(0,0,0)
        dd[m[3]]=dd.get(m[3],fmpq(0))+c
    return fmpq_poly([dd.get(j,fmpq(0)) for j in range(max(dd,default=-1)+1)])
def x_coefficients(f):
    return [univ(coef(f,2,k)) for k in range(int(f.degrees()[2])+1)]
A,B,D=[univ(coef(L,2,j)) for j in (2,1,0)]
def quadratic_resultant(G):
    # Independent norm formula over Q(y)[x]/(A*x²+B*x+D), then exact
    # cancellation gives a polynomial identity valid also at A=0.
    coeff=x_coefficients(G);degree=len(coeff)-1;k=0
    for j in range(degree,1,-1):
        c=coeff[j]
        if not c:continue
        coeff=[A*v for v in coeff]
        coeff[j]-=c*A;coeff[j-1]-=c*B;coeff[j-2]-=c*D;k+=1
        assert not coeff[j]
    r0,r1=coeff[:2]
    N=A*r0*r0-B*r0*r1+D*r1*r1
    exponent=degree-2*k-1
    if exponent>=0:return N*A**exponent
    result,rem=divmod(N,A**(-exponent));assert not rem
    return result
resultants=[]
for rec in d['rows'][:2]:
    i,j=map(int,rec['pair'])
    ui,vi=coef(raw[i+1],0,1),coef(raw[i+1],0,0)
    uj,vj=coef(raw[j+1],0,1),coef(raw[j+1],0,0)
    W=fmpq_mpoly(rec['minor'],C)
    assert ui*vj-uj*vi==multiply_units(guards,rec['minor_guard_powers'],rec['minor_content'])*W
    degree=rec['pressure_degree'];assert degree==int(W.degrees()[1])
    direct=sum((coef(W,1,k)*(-F0)**k*F1**(degree-k) for k in range(degree+1)),C.constant(0))
    G=fmpq_mpoly(rec['pressure_resultant'],C)
    assert direct==multiply_units(guards,rec['pressure_guard_powers'],rec['pressure_content'])*G
    norm=quadratic_resultant(G)
    R=fmpq_mpoly(rec['x_resultant'],C)
    expected=univ(multiply_units([y,y-1,5*y-2],rec['x_guard_powers'],rec['x_content'])*R)
    assert norm==expected
    resultants.append(univ(R));print('QUADRATIC_NORM_RESULTANT_PASS',rec['pair'],norm.degree(),flush=True)
guard=fmpq_poly([-1,3])**6
quot=[];qrecords=[]
for R in resultants:
    q,rem=divmod(R,guard);assert not rem
    den=math.lcm(*(int(c.q) for c in q.coeffs()));ints=[int(c*den) for c in q.coeffs()]
    co=math.gcd(*map(abs,ints));ints=[v//co for v in ints]
    assert q==fmpq(co,den)*fmpq_poly(ints)
    quot.append(ints);qrecords.append({'quotient_ascending':ints,'content':str(fmpq(co,den)),'degree':len(ints)-1})
for prime in [1009,32003,65521,101]:
    mods=[nmod_poly([v%prime for v in row],prime) for row in quot]
    if any(m.degree()!=len(q)-1 for m,q in zip(mods,quot)):continue
    gcd,u,v=mods[0].xgcd(mods[1])
    if gcd==1:break
else:raise AssertionError('no degree-preserving Bezout prime')
assert u*mods[0]+v*mods[1]==1
print('DEGREE_PRESERVING_BEZOUT_PASS',prime,[m.degree() for m in mods],flush=True)
# Independent rational boundary evaluation uses Python Fraction, not producer
# FLINT evaluation or its linear-row extraction.
X,Y,P=map(Fraction,[bd['remaining_x'],bd['y'],bd['pressure']])
def evaluate(f,hh=Fraction(0),pp=P,xx=X,yy=Y):
    return sum((Fraction(int(c.p),int(c.q))*hh**int(m[0])*pp**int(m[1])*xx**int(m[2])*yy**int(m[3])
                for m,c in f.to_dict().items()),Fraction(0))
l0=evaluate(L,xx=0);l1=evaluate(L,xx=1);l2=evaluate(L,xx=2)
aa=(l2-2*l1+l0)/2;bb=l1-l0-aa
assert l0==0 and aa and bb and X==-bb/aa
assert evaluate(L)==0 and all(evaluate(g) for g in guards)
assert evaluate(F1)!=0 and P==-evaluate(F0)/evaluate(F1)
assert evaluate(F)==0
rows=[]
for f in raw[1:]:
    zero=evaluate(f);one=evaluate(f,hh=Fraction(1));rows.append((one-zero,zero))
assert [[str(v) for v in row] for row in rows]==bd['geometric_rows']
i,j=bd['incompatible_pair'];det=rows[i][0]*rows[j][1]-rows[j][0]*rows[i][1]
assert det and det==Fraction(bd['determinant'])
out={'verified':True,'source':'resume_generic_E0simple.ms','guard_factors':d['guards'],
     'extra_equation':'L=0','two_pressure_resultant_pairs':[r['pair'] for r in d['rows'][:2]],
     'resultant_common_factor':'(3*y-1)^6','quotients':qrecords,'prime':prime,
     'bezout_ascending':[list(map(int,u.coeffs())),list(map(int,v.coeffs()))],
     'boundary_file':'resume_generic_E0_l0_boundary.json','seconds':time.time()-t,
     'conclusion':'No complex solution on E=0,L=0,g0!=0; exact-Q proof certificate'}
blob=json.dumps(out,indent=2);assert len(blob)<1900000
(base/'resume_generic_E0_l0_certificate.json').write_text(blob)
print('EXACT_Q_E0_L0_EXCLUSION_PASS',time.time()-t,flush=True)
