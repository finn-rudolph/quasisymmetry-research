"""Find out-of-domain arclength derivative terms in ba4. No table regeneration."""
from pathlib import Path
import re
p=Path("lean-pressure/QS/Proofs/QuarticRigidityBoundLongPart0.lean")
count=0
for lineno,s in enumerate(p.read_text().splitlines(),1):
    if s.startswith('def ba4_'): name=s.split()[1]
    m=re.search(r'Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)',s)
    if m and (int(m[3])>>88)&255:
        print(lineno,name,int(m[2]) if m[1]=='ofNat' else -1-int(m[2]),m[3])
        count+=1
print(count,'terms with nonzero base-256 digit 11')
