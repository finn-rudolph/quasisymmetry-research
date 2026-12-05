"""Compute raw faces at the generic divisor of a surface projection to (t,x).

On this chart y has pole lambda+1, s has pole at most lambda and each
application of D loses at most lambda. All exponents are in t-units.
"""
from collections import defaultdict
from fractions import Fraction
from super_faces import polys, NAMES, R
from fast_chart import chart
from irregular_jets import G

def main():
    pol=polys()
    print('critical H30',chart('H30').get((0,1,0)),chart('H30').get((0,0,0)))
    print('raw C3',pol['C3'])
    y=G['y']
    pol=dict(pol)
    pol['trace_remainder']=pol['L4_W11']+4*y*pol['C3']
    for k,poly in pol.items():
        groups=defaultdict(dict)
        for e,a in poly.terms():
            sj=[int(e[NAMES.index('s' if j==0 else 's'+str(j))]) for j in range(11)]
            yj=[int(e[NAMES.index('y' if j==0 else 'y'+str(j))]) for j in range(11)]
            w0=int(e[0])-sum(yj)
            w1=-sum((i+1)*(j+h) for i,(j,h) in enumerate(zip(sj,yj)))
            groups[w0,w1][e]=a
        # Compare lower hull over lambda>0.
        walls={Fraction(0)}
        for (a,b) in groups:
            for (c,d) in groups:
                if b!=d and (q:=Fraction(c-a,b-d))>0:walls.add(q)
        ordered=sorted(walls)
        probes=sorted(set(ordered)|{(a+b)/2 for a,b in zip(ordered,ordered[1:])}|{ordered[-1]+1})
        last=None
        for p in probes:
            if p==0:continue
            m=min(a+b*p for a,b in groups)
            where=tuple(sorted((a,b) for a,b in groups if a+b*p==m))
            if where==last:continue
            print(k,'at',p,'layers',where)
            for ab in where:
                f=R.from_dict(groups[ab]); print(f)
            last=where
    print('complete')
if __name__=='__main__':main()
