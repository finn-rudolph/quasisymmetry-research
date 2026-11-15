"""Exact generic geometry-pivot-zero chart by rational w substitution.

Z=x*(y-1)*(3*y-2*w)-y=0 implies y!=1 and
w=y*(3*x*(y-1)-1)/(2*x*(y-1)). No denominator stratum is discarded.
Input rows are already the audited generic system. Obtain compute slot.
"""
import json,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
start=time.time();prefix='swarm/X30/runs/scope_z0'
source='swarm/X30/runs/normalized_mode2_generic.json'
d=json.loads(Path(source).read_text());old=d['variables'];wi=old.index('w');si=old.index('sat')
names=['x','y','p','K2','T'];A=fmpq_mpoly_ctx.get(old,ordering='lex');B=fmpq_mpoly_ctx.get(names,ordering='lex')
X,Y=[fmpq_mpoly(v,B) for v in ['x','y']]
N=Y*(3*X*(Y-1)-1);D=2*X*(Y-1)
guards=[X,Y,Y-1,X*(Y-1)*(Y-2)+Y,X*(Y-1)*(Y-4)+Y,-X*(Y-1)*(Y+2)+Y]
old_indices=[old.index(v) for v in names];records=[];equations=[]
for text in d['equations']:
    f=fmpq_mpoly(text,A)
    if any(mon[si] for mon in f.monoms()):continue
    degree=max(mon[wi] for mon in f.monoms());groups=[{} for _ in range(degree+1)]
    for mon,co in zip(f.monoms(),f.coeffs()):
        new=tuple(int(mon[i]) for i in old_indices);k=int(mon[wi])
        groups[k][new]=groups[k].get(new,fmpq(0))+co
    poly=B.constant(0)
    for k,terms in enumerate(groups):poly+=B.from_dict(terms)*N**k*D**(degree-k)
    removed=[]
    for guard in guards:
        count=0
        while poly:
            q,r=divmod(poly,guard)
            if r:break
            poly=q;count+=1
        removed.append(count)
    assert poly
    lcm=math.lcm(*(int(c.q) for c in poly.coeffs()));integers=poly*lcm
    content=math.gcd(*(abs(int(c.p)) for c in integers.coeffs()))
    if integers.coeffs()[0]<0:content=-content
    integer=integers/content;scale=fmpq(content,lcm)
    equations.append(str(integer))
    records.append({'source_equation':text,'w_degree':int(degree),'removed_guard_powers':removed,
                    'rational_content':str(scale),'equation':str(integer)})
    print('row',len(records),'terms',len(integer),'degree',int(integer.total_degree()),'removed',removed,'seconds',time.time()-start,flush=True)
assert len(records)==7
guard_product=B.constant(1)
for g in guards:guard_product*=g
C=fmpq_mpoly_ctx.get(['sat']+names,ordering='lex')
guard_equation=C.from_dict({(1,)+tuple(map(int,mon)):co for mon,co in zip(guard_product.monoms(),guard_product.coeffs())})-1
equations.append(str(guard_equation));outvars=['sat','K2','T','p','y','x']
assert all('(' not in e and ')' not in e for e in equations)
meta={'source':source,'variables':outvars,'term_variables':names,'w_numerator':str(N),'w_denominator':str(D),
      'guards':[str(g) for g in guards],'guard_equation':str(guard_equation),'records':records,
      'equations':equations,'seconds':time.time()-start}
encoded=json.dumps(meta,separators=(',',':'));assert len(encoded.encode())<2_000_000
Path(prefix+'_system.json').write_text(encoded)
ms=','.join(outvars)+'\n0\n'+',\n'.join(equations)+'\n';assert len(ms.encode())<2_000_000
Path(prefix+'_system.ms').write_text(ms)
Path(prefix+'_system.sing').write_text('ring r=0,('+','.join(outvars)+'),dp;\nideal I='+',\n'.join(equations)+';\n')
print('EXACT Z0 CHART EXPORTED',len(ms),'bytes',time.time()-start,'seconds',flush=True)
