# Last updated 2026-11-27 00:05 by X47
"""At g1=0 reduce two finite-fibre variables exactly by low-row resultants and isolate exceptional (h,s)."""
import sys
from edgeforms import build
from functools import reduce
ns,ctx,fs=build(sys.argv[1])
fs=[f.subs({'g':0}) for f in fs]
print('degrees in x,z,w', [tuple(map(int,f.degrees()[:3])) for f in fs],flush=True)
zero=[f.subs({'z':0}) for f in fs]
d=reduce(lambda a,b:a.gcd(b),zero)
print('g=0,z=0 gcd',d.factor(),flush=True)
small=sorted(range(len(fs)),key=lambda i:len(fs[i]))
F=fs[small[0]]
for j in small[:5]:
    v=fs[j].subs({'z':0})
    print('w-face',j, [(str(q) if len(q)<22 else (len(q),q.degrees()),e) for q,e in v.factor()[1]],flush=True)
out=[]
for j in small[1:]:
    r=F.resultant(fs[j],ns.index('w'))
    if r:
        out.append(r)
        d=reduce(lambda a,b:a.gcd(b),out)
        print('resultant',j,'terms',len(r),'gcd shape',[(str(q) if len(q)<12 else (len(q),q.degrees()),e) for q,e in d.factor()[1]],flush=True)
        if not d.degrees()[1] or len(out)>=5: break
