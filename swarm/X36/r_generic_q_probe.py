"""Bounded exact-Q Groebner probe for the generic pressure dG-line jet."""
import json
from pathlib import Path
import subprocess

R=Path('swarm/X36/runs');stem=R/'RgenericQ_p0_L12'
m=json.loads(Path(str(stem)+'.json').read_text())
s=''.join(Path(p).read_text() for p in m['input_parts'])
names,field,body=s.split('\n',2);assert field=='0'
inp=R/'RgenericQ_basis.sing'
inp.write_text('ring r=0,('+names+'),dp;\noption(redSB);\nideal I='+body.strip()+';\nideal G=std(I);\nprint("BASIS"); print(string(G));\nquit;\n')
with (R/'RgenericQ_basis.txt').open('w') as out:
    result=subprocess.run(['timeout','60','Singular','-q',str(inp)],stdout=out,stderr=subprocess.STDOUT)
print('SINGULAR_RETURN',result.returncode,flush=True)
