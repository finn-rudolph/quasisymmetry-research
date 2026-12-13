"""Signed lifting of X151's degree-seven row N."""
from compact import *
from pole7 import build,signed
from collections import Counter
def split(full=0):
 a,F=build(bool(full))
 q,P=signed(a,{k:f for k,f in F.items() if k in ['N','A','B']})
 for k,f in P.items():
    h=coeff(q,f)
    print(k,len(h),'face data',flush=True)
    t=Counter()
    for (r,s,e,L,vars),v in h.items():
        t[(e,L,s)]+=len(v)
    print(sorted(t.items(),key=lambda x:-x[0][1]),flush=True)
 return q,P
def coeff(q,f,degree=5):
 h=defaultdict(dict)
 for mon,C in f.to_dict().items():
    d={k:int(i) for k,i in zip(q.names,mon) if i}
    k=d.pop('k',0)-d.pop('ki',0)
    assert k%2==0
    L=k//2
    r=s=0
    e=degree-d.get('x',0)
    jets=[]
    for j in range(9):
        b=d.pop('R'+str(j),0);w=d.pop('q'+str(j),0)
        r+=b;s+=w;e-=(1+j)*b+(j-1)*w
        jets.extend(['R'+str(j)]*b+['q'+str(j)]*w)
    d['n']=d.pop('nu',0)
    t=h[(r,s,e,L,tuple(jets))]
    key=tuple(sorted(d.items()))
    t[key]=t.get(key,0)+C
 return h
if __name__=='__main__':split(*map(int,sys.argv[1:]))
