"""Independent literal-monomial parser/Horner audit of the Z=0 chart."""
import json,time,re
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
start=time.time();prefix='swarm/X30/runs/scope_z0'
d=json.loads(Path(prefix+'_system.json').read_text())
B=fmpq_mpoly_ctx.get(d['term_variables'],ordering='lex')
N=fmpq_mpoly(d['w_numerator'],B);D=fmpq_mpoly(d['w_denominator'],B)
guards=[fmpq_mpoly(v,B) for v in d['guards']]
X,Y=[fmpq_mpoly(v,B) for v in ['x','y']]
assert D*(2*Y-1)-N==guards[3]
assert D*(2*Y-2)-N==guards[4]
assert D*(Y-1)-N==guards[5]
assert 3*X*(Y-1)*Y-N-Y==0
for i,rec in enumerate(d['records']):
    # The source is fully expanded integer polynomial text. A plain Python
    # parser is independent of the producer's FLINT polynomial parser and
    # avoids quadratic-time symbolic Add canonicalization on large rows.
    text=rec['source_equation'].replace(' ','');assert '(' not in text and ')' not in text
    groups=[{} for _ in range(rec['w_degree']+1)];maxw=0
    for term in re.findall(r'[+-]?[^+-]+',text):
        coefficient=-1 if term.startswith('-') else 1
        term=term.lstrip('+-');powers={name:0 for name in ['w']+d['term_variables']}
        for factor in term.split('*'):
            if factor.isdigit():coefficient*=int(factor);continue
            bits=factor.split('^');name=bits[0];exponent=1 if len(bits)==1 else int(bits[1])
            assert len(bits)<=2 and name in powers and exponent>=0,(name,factor)
            powers[name]+=exponent
        ww=powers['w'];maxw=max(maxw,ww);mon=tuple(powers[name] for name in d['term_variables'])
        groups[ww][mon]=groups[ww].get(mon,fmpq(0))+fmpq(coefficient)
    degree=maxw;assert degree==rec['w_degree']
    coefficients=[B.from_dict(groups[k]) for k in range(degree,-1,-1)]
    value=coefficients[0]
    for j,co in enumerate(coefficients[1:],1):value=value*N+co*D**j
    expected=fmpq_mpoly(rec['equation'],B)*fmpq(rec['rational_content'])
    for g,e in zip(guards,rec['removed_guard_powers']):expected*=g**e
    assert value==expected,('chart identity',i)
    print('row',i+1,'PASS',round(time.time()-start,3),flush=True)
print('seven exact polynomial substitution identities independently verified PASS',flush=True)
ms=Path(prefix+'_system.ms').read_text().splitlines()
assert ms[0]==','.join(d['variables']) and ms[1]=='0'
assert '\n'.join(ms[2:])+'\n'==',\n'.join(d['equations'])+'\n'
assert '(' not in ''.join(d['equations']) and ')' not in ''.join(d['equations'])
print('Z=0 relation, transformed guards, expanded solver text PASS',flush=True)
Path(prefix+'_audit.json').write_text(json.dumps({'passed':True,'method':'independent literal monomial parser and homogeneous Horner identities',
    'seconds':time.time()-start},indent=2))
print('elapsed',time.time()-start,flush=True)
