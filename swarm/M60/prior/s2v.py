import sys
sys.path.insert(0,'swarm/M46')
import m46lib
core = m46lib.load_core('stage10')
for i,f in enumerate(core):
    ds=[max(e[k] for e in f) for k in range(5)]
    tdx=max(sum(e) for e in f); tdp=max(sum(a) for v in f.values() for a in v)
    td=max(sum(e)+sum(a) for e,v in f.items() for a in v)
    print(i, 'deg in (s1v,s2v,nr2,nr3,ni2)=',ds,'tdeg unknowns',tdx,'param deg',tdp,'total',td,'terms',sum(len(v) for v in f.values()))
