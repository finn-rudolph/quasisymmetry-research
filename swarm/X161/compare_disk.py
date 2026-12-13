"""Check all raw rows against X152 with both choices of the axial equation."""
import traceback
from complex_disk import Disk
from rows import combine,poly,transfer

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
        def project(a):
            assert all(not e or name in env for name,e in zip(r.names,a.degrees()))
            return d.red(a.compose(*(env.get(c,d.zero) for c in r.names)))
        for name,v in r.d.items():
            assert d.D(env[name])==project(v)
        print('derivation matches on',len(r.d),'generators',flush=True)
        def match(key,a,f):
            b=project(a)
            print(key,len(a),len(f),'mismatches',len(b-f),flush=True)
            if b!=f:
                print(str(b-f)[:300])
                raise ValueError(key)
        for key,f in alt.items():match(key,rows[key],f)
        if not use_norm:
            names=['Q2','C32','Q3','C43','Q4']
            F=combine(r,{k:rows[k] for k in names})
            G=combine(d,{k:alt[k] for k in names},parse=lambda line:project(poly(r,line)))
            for key,f in G.items():match('reduced '+key,F[key],f)
    print('PASS')
if __name__=='__main__':
    try:main()
    except Exception:traceback.print_exc();raise SystemExit(3)
