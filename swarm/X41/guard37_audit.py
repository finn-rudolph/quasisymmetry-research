# Last updated 2026-11-22 15:55 by X41 (Codex), guard-audit assistant
"""Read-only arithmetic audit of reduced-line37 guards and pivot constants.
No solver call. Reports every rational content numerator/denominator divisible
by37 and the union of primitive parameter guard factors on h=1.
"""
import gzip,json
from pathlib import Path
from flint import fmpz,fmpq_mpoly_ctx,Ordering
from reduced_line37 import polynomial,NAMES,P,at19
HERE=Path(__file__).resolve().parent
with gzip.open(HERE/'runs'/'reduced_L11.json.gz','rt') as f:d=json.load(f)
ctx=fmpq_mpoly_ctx.get(NAMES,ordering=Ordering.degrevlex)
entries=[('guard'+str(i),s) for i,s in enumerate(d['guards'])]
entries += [('pivot:'+n+':'+row['lab'],row['r'][n]) for n,row in d['pivots']]
bad=[];factors=set();control_zero=[]
for label,text in entries:
    f=polynomial(text,ctx)
    den,num=fmpz(1),fmpz(0)
    for c in f.coeffs():den=den.lcm(c.q)
    for c in f.coeffs():num=num.gcd(c.p*(den//c.q))
    if int(den)%P==0 or int(num)%P==0:
        bad.append((label,'denominator37' if int(den)%P==0 else 'numerator37',text))
    primitive=f*den/num
    if at19(str(primitive))==0:control_zero.append(label)
    content,fac=primitive.factor()
    factors.update(str(q) for q,e in fac if not q.is_constant())
print('guard/pivot entries audited',len(entries))
print('bad rational contents',bad)
print('primitive h=1 parameter factors',sorted(factors))
print('primitive guards/pivots vanishing at known g19 control',control_zero)
assert not control_zero
