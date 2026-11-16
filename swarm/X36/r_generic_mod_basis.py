"""Reduce the exact-Q R model modulo another prime and inspect its basis."""
import json
import re
import subprocess
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx

R=Path('swarm/X36/runs');prime=65521
m=json.loads((R/'RgenericQ_p0_L12.json').read_text())
s=''.join(Path(p).read_text() for p in m['input_parts']);names,_,body=s.split('\n',2)
ns=names.split(',');C=fmpq_mpoly_ctx.get(ns,ordering='degrevlex')
equations=[fmpq_mpoly(t,C) for t in body.strip().split(',\n')]
def reduce(f):
    terms=[]
    for mon,c in f.to_dict().items():
        v=int(c.numerator)*pow(int(c.denominator),-1,prime)%prime
        term=[str(v)]+[n+('^'+str(d) if d>1 else '') for n,d in zip(ns,mon) if d]
        terms.append('*'.join(term))
    return '+'.join(terms) or '0'
inp=R/'RgenericQ_reduced65521.ms';inp.write_text(names+'\n'+str(prime)+'\n'+',\n'.join(map(reduce,equations))+'\n')
with (R/'RgenericQ_reduced65521.solver.txt').open('w') as log:
    r=subprocess.run(['timeout','30','msolve','-f',str(inp),'-o',str(R/'RgenericQ_reduced65521.answer'),'-t','6','-g','2'],stdout=log,stderr=subprocess.STDOUT)
print('RETURN',r.returncode)
