"""Pure-Python literal modular evaluation, independent of FLINT and msolve."""
import hashlib,json,re
from pathlib import Path
b=Path('swarm/X30/runs');p=32003;y=17860;a=13325;x=a*y*pow(y-1,-1,p)%p
g1=(x*(y-1)*(y-2)+y)%p;g2=(x*(y-1)*(y-4)+y)%p;g3=(-x*(y-1)*(y+2)+y)%p
guard=x*y*(y-1)*g1*g2*g3%p;assert guard;sat=pow(guard,-1,p);point={'sat':sat,'y':y,'x':x}
path=b/'resume_z0_project120_p32003.ms';raw=path.read_text();lines=raw.splitlines();assert lines[:2]==['sat,y,x','32003'];eqs='\n'.join(lines[2:]).split(',');assert len(eqs)==6
values=[];counts=[]
for expr in eqs:
    expr=re.sub(r'\s+','',expr);assert expr and not any(c in expr for c in '()/')
    tokens=re.findall(r'[+-]?[^+-]+',expr);assert ''.join(tokens)==expr
    total=0
    for token in tokens:
        v=-1 if token.startswith('-') else 1;token=token.lstrip('+-');assert token
        for part in token.split('*'):
            if part.isdigit():v=v*int(part)%p;continue
            bits=part.split('^');assert 1<=len(bits)<=2 and bits[0] in point
            exponent=1 if len(bits)==1 else int(bits[1]);assert exponent>=0
            v=v*pow(point[bits[0]],exponent,p)%p
        total=(total+v)%p
    values.append(total);counts.append(len(tokens))
out={'verified':not any(values),'prime':p,'point':point,'a':a,'guard':guard,'guard_factors':[x,y,(y-1)%p,g1,g2,g3],
     'residuals':values,'term_counts':counts,'source':str(path),'sha256':hashlib.sha256(raw.encode()).hexdigest(),
     'method':'pure Python integer arithmetic; literal monomial parser; no algebra package'}
(b/'resume_z0cert_witness_literal.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True);assert out['verified']
