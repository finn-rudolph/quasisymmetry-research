import sys
from pathlib import Path
sys.path.append(str(Path('swarm/X153').resolve()))
from hnormal import Horizon,expr,sp
def load():
    q=Horizon('u')
    q.extend()
    return q
def diff(q):
    g=q.g
    v,x,a,b,s,y,c,l,K=(g[j] for j in "v x a b s y c m K".split())
    # identify near angular graph. set x=0, a=-y/4.
    for j,h in {**q.F,'R':q.Q}.items():
        base=h.subs(dict(c=0,m=0,K=0))
        rem=h-base
        if j in ('m','c','K'):print(j,rem,flush=True);continue
        print(j,len(rem),flush=True)
        norm=q.map(rem,x=q.zero,a=-y/4,K=q.zero)
        for k,h1 in q.parts(norm,dict(c=1,m=1)).items():
            if k>3:continue
            print(k,len(h1),str(h1)[:710],flush=True)
if __name__=='__main__':diff(load())
