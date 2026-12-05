"""Divide by the exact pair of base models where the two F=L branches meet."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K

def main(engine):
    fs=angular(engine,5,2)
    req=['W','B','B2','Z','DW','DB','DB2','DZ','H','DH','DDH']
    rows={k:s.cancel(fs[k].subs({l:1,j:(4-o)*a**2/f})) for k in req}
    base=w*(f+16*w-1)
    cof={k:s.cancel(v.subs(a,0)/base) for k,v in rows.items()}
    z={f:1,a:0,w:0}
    div={k:s.cancel((cof['W']*v-cof[k]*rows['W'])/a) for k,v in rows.items() if k!='W'}
    print('W base cofactor',cof['W'].subs(z),'constants',[(k,v.subs(z)) for k,v in div.items()],flush=True)
    for k in div:div[k]=div[k].subs(K,0)
    mm=s.Matrix([[s.factor(v.diff(i).subs(z)) for i in (w,f,a)] for v in div.values()])
    print('first columns',list(zip(div,mm.tolist())),flush=True)
    from angular_rank import minors
    print('angular first minors',minors(mm,3,[o]),flush=True)
    for oo in [4]:
        print('rank',oo,mm.subs(o,oo).rank(),flush=True)
    # On the special affine roots W is multiple. H regular has a unit pivot at f=1/4.
    z0={w:(1-f)/16,a:0}
    for f0 in [-s.Rational(1,3),s.Rational(1,4)]:
        zz={w:(1-f0)/16,a:0,f:f0}
        print('singular affine',f0,flush=True)
        print('w,a columns',[(k,[s.factor(v.diff(i).subs(zz)) for i in (w,a)]) for k,v in rows.items()],flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
