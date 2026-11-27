# Last updated 2026-11-27 03:59 by X47
"""First affine normal system on the finite P/h chart at each exceptional z wall."""
import argparse
from flint import fmpq
from qslib import singular
from structure import polynomials

def run(path):
    names,R,fs=polynomials(path)
    x,z,w,h,s,a=R.gens()
    P=768*z**3*s+64*z*s**2*a-256*z*w*s+16*z**2*a-2*s**2*a+3*s*a**2+8*w*s-2*z*a
    U=[f.subs({'h':0})/P for f in fs]
    V=[f.derivative(3).subs({'h':0}) for f in fs]
    assert all(int(c.q)%65521 for m in U+V for c in m.coeffs())
    for c in (fmpq(1,24),fmpq(1,32)):
        variables=['x','w','s','g','h','iv']
        # Re-use the free h slot for the ratio P/h. Both coefficient lists have h-degree zero.
        rows=[f.subs({'z':c})+h*g.subs({'z':c}) for f,g in zip(V,U)]
        rows.append(P.subs({'z':c}))
        sc=[singular.ring(65521,variables),singular.ideal(rows,char=65521),
            'ideal J=I,iv*s-1;ideal B=std(J);',
            singular.emit('dim','dim(B)'),singular.emit('size','size(B)'),
            singular.emit('first','string(B[1])')]
        ans=singular.run('\n'.join(sc),timeout=10,max_rss_gb=0.3,cores='4-7')
        print('centre',c,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
        if not ans.ok:raise SystemExit(3)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('rows')
    run(parser.parse_args().rows)
