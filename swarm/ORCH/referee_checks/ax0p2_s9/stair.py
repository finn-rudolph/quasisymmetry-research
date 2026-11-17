import re,sys
txt=open(sys.argv[1]).read()
hdr=[l for l in txt.splitlines() if l.startswith('#variable order')][0]
V=[v.strip() for v in hdr.split(':',1)[1].split(',')]
body=txt[txt.index('['):].strip().rstrip(':').strip()[1:-1]
els=body.split(',\n')
mono=re.compile(r'([A-Za-z]\w*)\^(\d+)')
L=[]
for e in els:
    t=e.replace('\n','').split('+')[0]
    d=dict((m.group(1),int(m.group(2))) for m in mono.finditer(t))
    L.append(tuple(d.get(v,0) for v in V))
n=len(V)
def divides(a,b): return all(x<=y for x,y in zip(a,b))
def standard(m): return not any(divides(l,m) for l in L)
# BFS over standard monomials
from collections import deque
seen={tuple([0]*n)}; q=deque(seen); cnt=0; hmax=0
while q:
    m=q.popleft(); cnt+=1; hmax=max(hmax,m[V.index('h')])
    for i in range(n):
        mm=list(m); mm[i]+=1; mm=tuple(mm)
        if mm not in seen and standard(mm):
            seen.add(mm); q.append(mm)
    if cnt>3_000_000: print('too many'); break
print('vars',V); print('degree (number of standard monomials) =',cnt,' max h exponent among standard monomials =',hmax)
