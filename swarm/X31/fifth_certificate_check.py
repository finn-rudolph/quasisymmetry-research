"""Validate exported generators and rerun the exact-Q Bezout multiplication.

Run only via swarm/sw run X31. The inherited wrapper enforces affinity,
memory, and thread limits. No expanded multiplier artifact is written.
"""
import json,subprocess,time
from pathlib import Path
import sympy as s
t0=time.time()
p=Path('swarm/X31/fifth_certificate.sing')
source=p.read_text()
actual=source.split('ideal I=',1)[1].split(';',1)[0].split(',')
data=json.load(open('swarm/X31/runs/fifth_complete.json'))
sat,A,x,r=s.symbols('sat A x r')
expected=[s.sympify(v) for v in data['conditions']]+[sat*A*x*r*(A*A-1)-1]
assert len(actual)==len(expected)==7
assert all(s.expand(s.sympify(v.replace('^','**'))-w)==0 for v,w in zip(actual,expected))
print('EXPLICIT_GENERATORS_MATCH',flush=True)
proc=subprocess.run(['Singular','-q',str(p)],capture_output=True,text=True,timeout=240)
print(proc.stdout,end='',flush=True)
if proc.stderr:print(proc.stderr,flush=True)
assert proc.returncode==0,proc.returncode
assert 'EXACT_Q_BEZOUT_PASS' in proc.stdout and 'FAIL' not in proc.stdout
print('FIFTH_ORDER_EXACT_Q_CERTIFICATE_PASS',round(time.time()-t0,2),flush=True)
