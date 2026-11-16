"""Exact-Q verification of the fourth-order RUR, Sturm counts and sign tests.

The msolve output is used solely as a proposed certificate: all identities,
root counts, and physical signs are independently checked over Q.
Completeness additionally uses the exact-Q dimension58 computation.
"""
import json,time,math
from pathlib import Path
import sympy as s
from flint import fmpq_poly,fmpq
OUT=Path('swarm/X31/runs');t0=time.time()
raw=s.sympify((OUT/'pressure_double_p0_param.txt').read_text().strip().rstrip(':').replace('^','**'))
parts=raw[1][5][1]
def rational(v):return fmpq(int(s.numer(v)),int(s.denom(v)))
def poly(v):return fmpq_poly([rational(c) for c in v[1]])
P,D=poly(parts[0]),poly(parts[1])
coord=[(poly(q[0]),int(q[1])) for q in parts[2]]
assert P.degree()==58 and D==P.derivative()
gg,U,V=D.xgcd(P)
assert gg==1
invD=U%P
parameter=fmpq_poly([0,1])
coords=[(-N*invD/d)%P for N,d in coord]+[parameter]
print('RUR_SQUAREFREE_DEGREE58',round(time.time()-t0,2),flush=True)
z,A,r,x=s.symbols('z A r x');vars=(z,A,r,x)
eqs=[s.sympify(q['poly']) for q in json.load(open(OUT/'pressure_double_reduced.json'))]+[z*x*A*(A*A-1)-1]
dimension_source=Path('swarm/X31/fourth_complete_dimension.sing').read_text()
dimension_generators=dimension_source.split('ideal I=',1)[1].split(';',1)[0].split(',')
assert len(dimension_generators)==4
assert all(s.expand(s.sympify(q.replace('^','**'))-f)==0 for q,f in zip(dimension_generators,eqs))
assert 'ring R=0,' in dimension_source
print('EXACT_Q_DIMENSION_INPUT_MATCHES_FOUR_GENERATORS',flush=True)
powers=[]
degrees=[max(s.degree(f,v) for f in eqs) for v in vars]
for C,deg in zip(coords,degrees):
    arr=[fmpq_poly([1])]
    for n in range(int(deg)):arr.append((arr[-1]*C)%P)
    powers.append(arr)
for k,f in enumerate(eqs):
    rr=fmpq_poly([])
    for mon,c in s.Poly(f,*vars).terms():
        term=fmpq_poly([rational(c)])
        for j,e in enumerate(mon):
            if e:term=(term*powers[j][e])%P
        rr=(rr+term)%P
    assert not rr,('RUR residual',k)
    print('EXACT_RUR_IDEAL_RESIDUAL_ZERO',k,round(time.time()-t0,2),flush=True)

def prim(f):
    coeffs=[int(c) for c in f.numer()]
    g=math.gcd(*coeffs)
    return fmpq_poly([c//g for c in coeffs])
st=[prim(P),prim(P.derivative())]
while st[-1].degree()>0:st.append(prim(-(st[-2]%st[-1])))
assert st[-1].degree()==0
def variations(signs):
    signs=[q for q in signs if q]
    return sum(a!=b for a,b in zip(signs,signs[1:]))
def sign(v):return int(v>0)-int(v<0)
def at(q):return variations([sign(p(q)) for p in st])
vm=variations([sign(p.leading_coefficient())*(-1)**p.degree() for p in st])
vp=variations([sign(p.leading_coefficient()) for p in st])
assert vm-vp==10
print('EXACT_STURM_TOTAL_REAL_ROOTS',vm-vp,round(time.time()-t0,2),flush=True)

# The ten rational boxes from msolve are proposals only. Sturm's theorem
# checks their root counts independently and the total count checks coverage.
boxdata=s.sympify((OUT/'pressure_double_p0_solution.txt').read_text().strip().rstrip(':'))
boxes=[tuple(rational(c) for c in row[3]) for row in boxdata[1][1]]
assert len(boxes)==10
assert all(a<b for a,b in boxes)
assert all(boxes[j][1]<boxes[j+1][0] for j in range(9))
def mulint(a,b):
    vals=[aa*bb for aa in a for bb in b]
    return min(vals),max(vals)
def evalint(p,box):
    v=(fmpq(0),fmpq(0))
    for c in reversed(list(p)):
        v=mulint(v,box);v=(v[0]+c,v[1]+c)
    return v
def intervalsign(a):
    if a[0]>0:return 1
    if a[1]<0:return -1
    return 0
NA,dA=coord[1]
assert dA>0
Am1=-NA-dA*D
records=[]
for j,box in enumerate(boxes):
    count=at(box[0])-at(box[1]);assert count==1
    # Refine only if elementary interval evaluation does not settle signs.
    for it in range(600):
        ds=intervalsign(evalint(D,box));asig=intervalsign(evalint(Am1,box))
        if ds and asig:break
        mid=(box[0]+box[1])/2
        if at(box[0])-at(mid)==1:box=(box[0],mid)
        else:box=(mid,box[1])
    assert ds and asig
    assert box[0]*box[1]>0
    positive_x=box[0]>0;above_A1=asig*ds>0
    physical=positive_x and above_A1
    records.append({'index':j,'x_interval':[str(q) for q in box],
                    'Sturm_count':count,'x_positive':positive_x,'A_above_1':above_A1,
                    'physical':physical,'refinements':it,
                    'sign_Pprime':ds,'sign_minus_NA_minus_dA_Pprime':asig})
    print('STURM_BOX',j,'xpositive',positive_x,'Aabove1',above_A1,'physical',physical,'refinements',it,flush=True)
assert sum(q['physical'] for q in records)==1
summary={'degree':58,'squarefree':True,'four_exact_substitution_remainders_zero':True,
         'real_roots':10,'physical_roots':1,'boxes':records,'seconds':time.time()-t0}
(OUT/'fourth_complete_rur.json').write_text(json.dumps(summary,indent=2)+'\n')
print('EXACT_RUR_STURM_ONE_PHYSICAL_ROOT_PASS',round(time.time()-t0,2),flush=True)
