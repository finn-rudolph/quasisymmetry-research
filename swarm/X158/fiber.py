"""Leading equations over the generic clock, at infinite curvature with bounded D log k."""
from first import build as rates
from full import build
from transfer import group,delta
from collections import defaultdict


def faces():
    r,rows=build()
    def lead(a):
        wt={'k':2,'L':-2,**{'T'+str(i):a for i in range(10)}}
        data={}
        for k,p in rows.items():
            parts=group(r,p,wt)
            w=max(parts)
            v=r.sub(parts[w],k=r.one,L=r.one)
            print('spin',a,'row',k,'weight',w,'terms',len(v),'forcing',len(delta(r,v)),flush=True)
            if len(v)<55:print(v,flush=True)
            data[k]=v
        return data
    return r,[lead(a) for a in (0,1,2,3,4)]


if __name__=='__main__':faces()
