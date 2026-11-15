import json,time
from pathlib import Path
from flint import fmpq,fmpq_mat
import sympy as s
T=time.time(); data=json.loads(Path('swarm/X19/runs/pencil_L11.json').read_text())
B=[fmpq_mat([[fmpq(x) for x in row] for row in block[:23]]) for block in data['blocks']]
n=20; top=[fmpq_mat([[M[i,j] for j in range(n)] for i in range(n)]) for M in B]
assert top[0]==fmpq_mat([[int(i==j) for j in range(n)] for i in range(n)])
x=s.symbols('x')
for k in [1,2]:
 p=top[k].charpoly(); poly=sum(s.Rational(str(p[i]))*x**i for i in range(len(p)))
 print('charpoly',k,s.factor(poly),flush=True)
print('commutatorrank',(top[1]*top[2]-top[2]*top[1]).rref()[1],flush=True)
print('bottom',[[[str(B[k][i,j]) for j in range(n)] for i in range(n,23)] for k in [1,2]],flush=True)
print('seconds',time.time()-T,flush=True)
