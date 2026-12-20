"""One original and candidate elaboration on the same cores, per selected module."""
from pathlib import Path
import re, subprocess, sys, tarfile
import bench

rev='2df7ddd7e6916ed4586db056f5026955ad5a0a98'
order=[['InvDegreeFour','EndSlowRules'],['InvScaledJets'],
       ['EndSliceFour'],['EndForceElimination','InvPoleLimits']]
typed=re.compile(r'\((-?\d+(?:/\d+)?) : (ℕ|ℝ|F|R)\)')


def erase(m):
    n=m[1]
    return n if n.isdigit() else '('+n+')'


def family_cases(cache,small):
    tasks={'header':dict(bench.cases(cache,small))['header']}
    chunks=[]
    for i,group in enumerate(order):
        chunk=[]
        for j,key in enumerate(group):
            p='QS/Data/Transverse'+key+'.lean'
            pp='lean-pressure/'+p
            if small:
                def show(r):
                    return subprocess.check_output(['git','show',r+':'+pp],text=True)
                old,new=show('9efd254'),show(rev)
            else:
                old=(cache/p).read_text()
                with tarfile.open(f'../in/ORCH-X315-{rev}.tar') as archive:
                    new=archive.extractfile(pp).read().decode()
            assert old!=new and typed.sub(erase,old)==typed.sub(erase,new), key
            tasks[key+'-orig']=(p,old)
            tasks[key+'-typed']=(p,new)
            pair=[key+'-orig',key+'-typed']
            chunk.extend(pair if (i+j)%2==0 else pair[::-1])
        chunks.append(chunk)
    return tasks,chunks


if __name__=='__main__':
    cache=Path(sys.argv[1]).resolve()
    small='--small' in sys.argv
    bench.run(cache,Path(sys.argv[2]).resolve(),small,family_cases(cache,small))
