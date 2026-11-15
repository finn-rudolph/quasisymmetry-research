"""Exact degree reduction via y=x*w, q=x*w^2 and y^2=x*q."""
import json,pathlib
from flint import fmpq_mpoly_ctx,fmpq_mpoly
src=pathlib.Path('swarm/X28/runs/circular_parametric_linear_reduced.sing').read_text()
eqs=src.split('ideal I=',1)[1].split(';',1)[0].split(',')[:-1]
oldnames=['h','P','x','w'];names=['h','P','x','y','q'];A=fmpq_mpoly_ctx.get(oldnames,ordering='degrevlex');B=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
res=[];shifts=[]
for text in eqs:
 f=fmpq_mpoly(text.strip(),A)
 shift=max(0,max((d+1)//2-c for a,b,c,d in f.monoms()))
 terms={}
 for (a,b,c,d),coef in zip(f.monoms(),f.coeffs()):terms[(a,b,c-(d+1)//2+shift,d%2,d//2)]=coef
 g=B.from_dict(terms)
 check={}
 for (a,b,c,d,e),coef in zip(g.monoms(),g.coeffs()):check[(a,b,c+d+e,d+2*e)]=coef
 assert A.from_dict(check)==f*fmpq_mpoly('x',A)**shift
 res.append(str(g));shifts.append(int(shift))
 print('shift',shift,'old degree',f.total_degree(),'new degree',g.total_degree(),'terms',len(g))
res+=['y^2-x*q','s0*y*(y-x)-1']
dictout={'variables':['s0']+names,'equations':res,'source':'swarm/X28/runs/circular_parametric_linear_reduced.sing','x_shifts':shifts,'substitution':{'y':'x*w','q':'x*w^2','s0_new':'s0_old/x'}}
pathlib.Path('swarm/X30/runs/cert_conic.json').write_text(json.dumps(dictout,indent=2))
pathlib.Path('swarm/X30/runs/cert_conic.sing').write_text('ring r=0,('+','.join(dictout['variables'])+'),dp;\nideal I='+',\n'.join(res)+';\n')
print('EXACT_SUBSTITUTION_PASS')
