"""Read back the 22 polynomials from the generated Lean source and
compare with X258's direct implementation of the pivot equations."""
import re
from pathlib import Path

src=Path('swarm/X258/compare.py').read_text().split('            assert not row("M")')[0]
exec(src+'''
        assert coeff(z) == parsed[case][1+2*(m-2)], (case,m,"z")
        assert coeff(y) == parsed[case][2+2*(m-2)], (case,m,"y")
        assert I == parsed[case][0], (case,m,"current")
        print(case, m, "complete corrections agree", flush=True)
''')

parsed={3:[],1:[]}
table=Path('lean-pressure/QS/Data/ClockProfileSteps.lean').read_text()
for kind,den,block in re.findall(r'let t := stepTerm \.(fast|linear) (\d+);\s*\[([^]]+)\]',table):
    case,cc=(3,1228) if kind=='fast' else (1,8497225)
    poly=zero
    prev=None
    for term in block.split(','):
        t=term.strip().replace('(','').replace(')','').split()
        assert len(t)==9 and t[0]=='t'
        exps=tuple(map(int,t[1:7]))
        assert prev is None or prev < exps
        prev=exps
        value=Q(int(t[7]),int(den))+g*Q(int(t[8])*cc,int(den))
        assert value
        for v,e in zip((D,W,E,F,R,C),exps):
            value*=v**e
        poly+=value
    parsed[case].append(poly)
for case in (3,1):
    assert len(parsed[case])==11
    derive(case)
