# Last updated 2026-11-27 03:57 by X47
"""Identify the pure-row lower ideal of Ann(h^3) after localization by the known guard."""
import argparse
from pathlib import Path
from qslib import singular

def run(path):
    names=['x','w','a','s','z','iv','h']
    pure=Path(path).read_text().strip()
    assert pure.startswith('ideal lower=') and pure.endswith(';')
    sc=[singular.ring(65521,names),pure,
        'poly P=768*z^3*s+64*z*s^2*a^2-256*z*w^4*s+16*z^2*a^2-2*s^2*a^2+3*s*a^4+8*w^4*s-2*z*a^2;',
        'poly guard=s*z*(8*z-1)*iv^16-1;ideal B=lower,guard; B=std(B);ideal E=h,P,guard; E=std(E);ideal J24=B,z-1/24; J24=std(J24);ideal J32=B,z-1/32; J32=std(J32);',
        singular.emit('pure_has_P','reduce(P,B)==0'),
        singular.emit('lower_subset_boundary','size(reduce(lower,E))==0'),
        singular.emit('B_dim','dim(B)'),
        singular.emit('wall24_dim','dim(J24)'),
        singular.emit('wall32_dim','dim(J32)'),
        singular.emit('wall24_has_w_pivot','subst(diff(P,w),z,1/24)!=0'),
        singular.emit('wall32_identity','subst(P,z,1/32)==3*(128*s*a^4-2*a^2+s)/128')]
    ans=singular.run('\n'.join(sc),timeout=15,max_rss_gb=0.2,cores='4-7')
    print(ans.summary(),ans.values if ans.ok else ans.output[-800:],flush=True)
    if not ans.ok:raise SystemExit(3)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('pure')
    run(parser.parse_args().pure)
