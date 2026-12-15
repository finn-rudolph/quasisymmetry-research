"""Check the hand-arranged Poly formulas and reproduce cornerC.

Use swarm/sw run X222 swarm/X222/forms.py from the repository root.
Lean checks the same identities against the actual row definitions.
"""
from pathlib import Path
import sympy as s

# Only use the pure helpers, never the file-writing part of the old generator.
exec(Path("swarm/X199/regroup.py").read_text().split('imports=')[0])
a,b,t,k,g,w,y,z,r,l,o,I,J,d,B,C,D=s.symbols('a b t k g w y z r l o I J d B C D')
def count(i):
    return weight(i)-int(5<=i<=8 or 12<=i<=15)
slots={0:k,1:1/k,3:s.Symbol("L"),4:b,5:1,6:w,7:y,8:z,9:g*k**2,12:t,
       16:t*g*k**2*(w-r)/2,17:t*g*k**2*(y-l)/2,18:t*g*k**2*(z-o)/2,
       19:0,25:B,26:J,27:C,35:I,37:D}
src=Path('lean-pressure/QS/Proofs/AlgSignedLimitPoly.lean').read_text()
formula=Path('lean-pressure/QS/Proofs/AlgSignedLimitFormula.lean').read_text()
def read(name):
    raw=src.split('def '+name+' ')[1].split(':=')[1].split('\n\n')[0]
    return s.sympify(raw.replace('^','**').replace('\n',''))
for row,m,scale in [('C',3,6*t*k**2),('M',4,2)]:
    n,H,_=split(row,m)
    P={A:c for A,c in H.items() if sum(map(weight,A))==n+m}
    if row=='C':
        corner=form({A:c for A,c in P.items() if sum(map(count,A))==m})
        assert ' '.join(corner.split()) in ' '.join(formula.split())
    E=sum(c*a**(m-sum(map(count,A)))*s.prod(slots[i] for i in A) for A,c in P.items())
    computed=scale*(g*read('p'+row.lower())+a*read('s'+row.lower()))
    difference=E.subs(D,2-4*B+2*C-d)-computed.subs('Z',(I**2+3*t*J)/k**2)
    assert s.rem(difference.expand(),t**2+1,t)==0
    print(row,len(P),'terms verified')
