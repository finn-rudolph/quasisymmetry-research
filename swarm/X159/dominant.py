"""Collect the top X-orders in Cartesian jets of p,T."""
import sys
sys.path.insert(0,'swarm/X152')
from full import build,group
def top():
    r,F=build()
    x,c,d=r.get('X c d')
    wt={'X':1,'c':3,'d':3}
    wt.update({s+str(i):i for s in 'PT' for i in range(10)})
    tab={}
    for key,f in F.items():
        f=r.sub(f,**{s:r.z for s in ['a','b','a3','b3','c3','d3']})
        m={'Q':2,'C':3,'M':4,'N':5}[key]
        unforced=r.sub(f,c=r.z,d=r.z)
        full=dict(wt)
        full.update({s+str(i):i+1 for s in 'PT' for i in range(10)})
        assert max(group(r,unforced,full))<=m+2
        h=group(r,f,wt)
        print(key,max(h),flush=True)
        assert max(h)==m
        t=r.sub(h[m],X=r.one)
        print(t,flush=True)
        tab[key]=t
    return r,tab
if __name__=='__main__':
    try:top()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

