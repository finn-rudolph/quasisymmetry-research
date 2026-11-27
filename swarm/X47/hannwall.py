# Last updated 2026-11-27 03:59 by X47
"""Use the previously exact first h-normal rows at the pivot walls, off the HANN3 support P=0."""
import argparse
from flint import fmpq
from qslib import singular
from structure import polynomials

def run(path):
    names,R,fs=polynomials(path)
    x,z,w,h,s,a=R.gens()
    P=768*z**3*s+64*z*s**2*a-256*z*w*s+16*z**2*a-2*s**2*a+3*s*a**2+8*w*s-2*z*a
    Q0=[f.subs({'h':0})/P for f in fs if f.subs({'h':0})]
    assert all(int(q.q)%65521 for f in fs+Q0 for q in f.coeffs())
    print('exact constant normal rows are P times',len(Q0),'p-integral polynomials',flush=True)
    for c in (fmpq(1,24), fmpq(1,32)):
        forms=[f.subs({'h':0,'z':c}) for f in fs]
        P0=P.subs({'z':c})
        quotient=[q.subs({'z':c}) for q in Q0]
        assert [P0*g for g in quotient if g]==[f for f in forms if f]
        G=s*P.subs({'z':c})
        variables=['x','w','s','g','iv']
        sc=[singular.ring(65521,variables),singular.ideal(forms,char=65521),
            'ideal J=I,iv*('+singular.poly(G,char=65521)+')-1;',
            'ideal B=std(J);',singular.emit('dim','dim(B)'),singular.emit('size','size(B)'),
            singular.ideal(quotient,char=65521), 'ideal Q=I,iv*s-1; Q=std(Q);',
            singular.emit('quotients_dim','dim(Q)'),singular.emit('quotients_size','size(Q)'),singular.emit('quotients_basis','string(Q)'),
            'ideal Qp=Q,'+singular.poly(P0,char=65521)+'; Qp=std(Qp);',
            singular.emit('quotients_dim_on_P','dim(Qp)')]
        if c==fmpq(1,24):
            sc+=['ideal Rg=g+iv/27,432*w-iv^2-5,s*iv-1; Rg=std(Rg);',
                singular.emit('graph','size(reduce(Q,Rg))==0 && size(reduce(Rg,Q))==0')]
        r=singular.run('\n'.join(sc),timeout=15,max_rss_gb=0.2,cores='4-7')
        print('centre',c,r.summary(),r.values if r.ok else r.output[-600:],flush=True)
        if not r.ok:raise SystemExit(3)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('rows')
    run(p.parse_args().rows)
