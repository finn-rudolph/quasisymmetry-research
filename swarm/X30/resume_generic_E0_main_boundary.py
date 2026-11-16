"""Exact rational y=1/3 boundary of all eight E0 main minors."""
import gzip,json,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpq_mpoly,fmpq_mpoly_ctx
t=time.time();b=Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(('x','y'),ordering='lex')
old=json.loads(gzip.decompress((b/'resume_generic_E0module.json.gz').read_bytes()))
extra=json.loads(gzip.decompress((b/'resume_generic_E0_more_minors.json.gz').read_bytes()))
records=old['minors']+extra['minors'];polys=[];y0=fmpq(1,3)
def specialize(f):
    vals={}
    for m,c in f.to_dict().items():vals[m[0]]=vals.get(m[0],fmpq(0))+c*y0**m[1]
    return fmpq_poly([vals.get(k,0) for k in range(max(vals,default=0)+1)])
for r in records:polys.append(specialize(fmpq_mpoly(r['poly'],C)))
G=polys[0];be=[fmpq_poly([1])]
for f in polys[1:]:
    G,u,v=G.xgcd(f);be=[u*h for h in be]+[v]
assert G and sum((h*f for h,f in zip(be,polys)),fmpq_poly([]))==G
guard=fmpq_poly([1])
for s in old['guards']:guard*=specialize(fmpq_mpoly(s,C))
power=max(0,G.degree());quotient,remainder=divmod(guard**power,G);assert not remainder
target=guard**power;multipliers=[quotient*h for h in be]
assert sum((h*f for h,f in zip(multipliers,polys)),fmpq_poly([]))==target
# Independent Fraction convolution checks the stored identity, including
# fresh source specialization without the producer's fmpq_poly operations.
def coeffs(f):return [Fraction(str(c)) for c in f.coeffs()]
def add(a,c):
    out=[Fraction(0)]*max(len(a),len(c))
    for i,v in enumerate(a):out[i]+=v
    for i,v in enumerate(c):out[i]+=v
    while out and not out[-1]:out.pop()
    return out
def mul(a,c):
    out=[Fraction(0)]*max(0,len(a)+len(c)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(c):out[i+j]+=u*v
    while out and not out[-1]:out.pop()
    return out
fresh=[]
for rec,f in zip(records,polys):
    p=fmpq_mpoly(rec['poly'],C);out=[Fraction(0)]*(int(p.degrees()[0])+1)
    for m,c in p.to_dict().items():out[int(m[0])]+=Fraction(str(c))*Fraction(1,3)**int(m[1])
    while out and not out[-1]:out.pop()
    assert out==coeffs(f);fresh.append(out)
total=[]
for h,f in zip(multipliers,fresh):total=add(total,mul(coeffs(h),f))
assert total==coeffs(target)
out={'verified':True,'y':'1/3','gcd_ascending':[str(c) for c in G.coeffs()],
     'rows':[r['rows'] for r in records],'specialized_polynomials':[[str(c) for c in f.coeffs()] for f in polys],
     'guard_ascending':[str(c) for c in guard.coeffs()],'guard_power':power,
     'multipliers':[[str(c) for c in h.coeffs()] for h in multipliers],
     'identity':'sum multipliers[i]*specialized_polynomials[i] = guard^guard_power',
     'independent_fraction_identity_verified':True,'seconds':time.time()-t,
     'meaning':'No common zero at y=1/3 on original g0*L nonzero chart'}
blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000
(b/'resume_generic_E0_main_boundary.json.gz').write_bytes(blob)
print('E0_MAIN_BOUNDARY_PASS','gcd',G,'guard_power',power,'seconds',time.time()-t,flush=True)
