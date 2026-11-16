"""Direct finite-field evaluation of source .ms contradicting claimed unit ideal."""
import json
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
b=Path('swarm/X30/runs');p=32003;y=17860;a=13325;x=a*y*pow(y-1,-1,p)%p
G1=(x*(y-1)*(y-2)+y)%p;G2=(x*(y-1)*(y-4)+y)%p;G3=(-x*(y-1)*(y+2)+y)%p
guard=x*y*(y-1)*G1*G2*G3%p;assert guard;sat=pow(guard,-1,p)
path=b/'resume_z0_project120_p32003.ms';lines=path.read_text().splitlines();assert lines[:2]==['sat,y,x','32003'];C=fmpq_mpoly_ctx.get(['sat','y','x'],ordering='lex');point=[sat,y,x];values=[]
for txt in '\n'.join(lines[2:]).split(','):
    f=fmpq_mpoly(txt.strip(),C);v=0
    for m,c in zip(f.monoms(),f.coeffs()):
        term=int(c.numerator)*pow(int(c.denominator),-1,p)%p
        for q,k in zip(point,m):term=term*pow(q,int(k),p)%p
        v=(v+term)%p
    values.append(v)
out={'prime':p,'coordinate_a':a,'point_sat_y_x':point,'guards_x_y_y1_G1_G2_G3':[x,y,(y-1)%p,G1,G2,G3],'source':str(path),'residuals':values,'all_zero':not any(values)}
(b/'resume_z0cert_witness.json').write_text(json.dumps(out,indent=2));print(out,flush=True)
assert not any(values)
