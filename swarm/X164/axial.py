"""Two classified particular P5 shapes at zero pressure slope and axial current."""
from pathlib import Path
import sys
import traceback
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X151'/'review'))
from curl import export

def read(case):
    names,rows=export(case,3)
    print('shape',case)
    ans={}
    for tag,f in rows.items():
        bins={}
        loc={s:sp.Symbol(s) for s in names}
        loc['omi']=1/loc['om']
        for ex,c in f.to_dict().items():
            t=dict(zip(names,ex))
            if t['I2'] or t['pp']:continue
            key=(tag,t.pop('k')-t.pop('L'),t.pop('w'))
            assert key[-1] in (0,1)
            a=sp.Rational(str(c))*sp.prod(loc[z]**int(v) for z,v in t.items() if v)
            bins[key]=bins.get(key,0)+a
        for k,v in sorted(bins.items()):
            v=sp.factor(v)
            if v:
                ans[k]=v
                print(k,v)
    return ans

if __name__=='__main__':
    try:
        for case in (1,2):read(case)
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
