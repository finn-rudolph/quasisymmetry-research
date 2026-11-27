# Last updated 2026-11-27 06:25 by X47
"""Order probes on the two exact z-wall fibres, retaining symbolic s."""
import argparse
from pathlib import Path
from flint import fmpq
from hcjets import P, residue
from hthick import polynomial_data
from qslib import msolve, singular

def run(a):
    _,rows=polynomial_data(a.hchart,a.depth)
    variables=['x','w','a','s','iv','H']
    for z in (fmpq(1,24),fmpq(1,32)):
        fs=[f.subs({'z':z}) for f in rows]
        terms=[{(3*int(x),4*int(w),2*int(a),int(s),0,int(h)):residue(c)
                for (x,_,w,h,s,a),c in f.terms()} for f in fs if f]
        terms.extend([{(0,0,0,1,4,0):1,(0,)*6:-1},{(0,0,0,0,0,a.depth+1):1}])
        path=Path(str(a.out)+f'_{z.q}.ms')
        info=msolve.write_input(path,terms,P,variables,keep_unused=True)
        print('z fixed',z,'s symbolic, rows',len(terms),'hash',info.sha256,flush=True)
        ans=msolve.run_msolve(path,mode='g2',linalg=2,max_pairs=300,threads=4,timeout=100,max_rss_gb=2.7)
        print(ans.summary(),flush=True)
        if not ans.answer.ok:continue
        sc=[singular.ring(P,variables),'ideal B='+',\n'.join(ans.answer.basis)+';', 'attrib(B,"isSB",1);']
        for j in range(2,a.depth+1):
            sc.append(singular.emit(f'h{j}',f'reduce(H^{j},B)==0'))
        out=singular.run('\n'.join(sc),timeout=40,max_rss_gb=2.7)
        print(out.summary(),out.values if out.ok else out.reason,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('hchart');p.add_argument('out');p.add_argument('--depth',type=int,default=5)
    run(p.parse_args())
