"""Most affine normal minors share the second degeneracy factor exactly."""
from affine_vanish import Free
def main(engine):
    ch=Free(engine,1);r=ch.r;g=r.g
    keys=['W30','W31','H41','H42','H43','H44']
    fs={k:ch.row(k) for k in keys}
    for k in keys:fs['D'+k]=ch.E(fs[k])
    base=dict.fromkeys(r.small,0)
    cols={k:[v.derivative(i).subs(base) for i in ('n','z')] for k,v in fs.items()}
    S2=512*g['U']*g['V']-24*g['L']*(g['U']+g['V'])+g['L']**2
    U,V=cols['W31']
    for k,(u,v) in cols.items():
        det=r.red(u*V-v*U)
        assert not det%S2,k
        print(k,'second factor divides',flush=True)
    print('complete')
if __name__=='__main__':
    import sys
    main(sys.argv[1])
