"""Compact polar chart over generic curvature, dividing velocities by rho.
Use U=p/rho, V=T/rho, C=1/rho, M=1/G, L=k^2/G, Z=n/(k^2 rho).
"""
import sys,os
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
from collections import defaultdict
sys.path.append(str(Path('swarm/X151').resolve()))
from polar import derive,group

def supports():
    r,F=derive()
    for nm,f,d,div in [('A',F['A'],2,0),('B',F['B'],3,0),('R',F['R']*r.k**2,4,1)]:
        tab=defaultdict(list)
        for mon,c in r.red(f).to_dict().items():
            w={s:int(z) for s,z in zip(r.names,mon) if z}
            h=(w.get('k',0)-w.get('ki',0))
            assert h%2==0
            h//=2
            m=w.get('gi',0)-w.get('G',0)+div
            a=w.get('x',0)+w.get('a',0)+w.get('b',0)+2*w.get('b1',0)
            u=w.get('p',0)+w.get('T',0)
            if m<0:u-=2*m;m=0
            C=d-a-u
            tab[h,m,C,u].append((w,c))
        print(nm, 'total',len(tab),'bad',[(key,len(val)) for key,val in sorted(tab.items()) if key[2]<max(0,-key[0])])
        for key,val in sorted(tab.items()):
            h,m,C,u=key
            if C<max(0,-h):print('BAD mono',key,val[0])
            if h>0:print('border',key,len(val))
if __name__=='__main__':supports()
