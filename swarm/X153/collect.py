from section import *
from pathlib import Path
import json
def collect(d=3,N=10,wm=0,wc=1):
    q=Expand();q.init(wc,wm,1)
    q.jets(d,N)
    q.solve(d)
    file=Path(__file__).with_name(f'R_{d}_{N}_{wm}_{wc}.txt')
    data=json.dumps([str(x) for x in q.rems])+'\n'
    print('bytes',len(data),flush=True)
    if len(data)<1800000:file.write_text(data)
    else:raise SystemExit(3)
if __name__=='__main__':
    import sys
    collect(*map(int,sys.argv[1:]))
