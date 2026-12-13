"""Check all raw rows against X152 with both choices of the axial equation."""
import traceback,sys
from complex_disk import Disk
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'X152'))
import transfer

def main():
    r,rows=transfer.raw()
    for use_norm in [False,True]:
        print('norm',use_norm,flush=True)
        if use_norm:
            r.norm=True
            rows=r.compute(4)
        d=Disk(use_norm)
        alt=d.compute()
        env=dict(d.g)
        x,p,t,n,L=d.get('X P0 T0 n L')
        for key,expr in [('P',p+x),('T',t+n*L**2)]:
            for j in range(10):
                env[key+str(j)]=expr
                if j<9:expr=d.D(expr)
        for key,f in alt.items():
            a=rows[key]
            assert all(not e or name in env for name,e in zip(r.names,a.degrees()))
            b=d.red(a.compose(*(env.get(c,d.zero) for c in r.names)))
            print(key,len(a),len(f),'mismatches',len(b-f),flush=True)
            if b!=f:
                print(str(b-f)[:300])
                raise ValueError(key)
    print('PASS')
if __name__=='__main__':
    try:main()
    except Exception:traceback.print_exc();raise SystemExit(3)
