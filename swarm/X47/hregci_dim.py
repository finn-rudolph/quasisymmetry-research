# Last updated 2026-11-27 07:53 by X47
"""Modular height on the degenerate x-pivot locus of the exact three-generator presentation."""
import argparse
from structure import polynomials
from qslib import singular

P=65521

def run(path):
    names,R,rows=polynomials(path)
    _,z,s,_=R.gens()
    D=rows[0].derivative('x')
    guard=s*z*(8*z-1)*(24*z-1)*(32*z-1)
    sc=[singular.ring(P,names+['iv']),singular.ideal(rows+[D],char=P),
        'ideal T=I,iv*('+singular.poly(guard,char=P)+')-1;',
        'option(redSB);ideal B=std(T);',
        singular.emit('basis_size','size(B)'),singular.emit('dim','dim(B)'),
        singular.emit('length','vdim(B)')]
    q=singular.run('\n'.join(sc),timeout=45,max_rss_gb=2.6,cores='4-7')
    print(q.summary(),q.values if q.ok else q.reason,flush=True)
    if not q.ok or int(q.values['dim'])>1:raise SystemExit(3)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('three');run(p.parse_args().three)
