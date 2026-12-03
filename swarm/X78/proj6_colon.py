"""Diagnostic of h-adic layers in the constant-free projective model at finite prime.

The leading equations alone do not justify transfer of all these quotients.
"""
import argparse
from proj6 import polynomials,run_check,PARAMS
from qslib import singular

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--level',type=int,choices=(5,6),default=5)
    ap.add_argument('--order',type=int,default=2)
    ap.add_argument('--omF',type=int,help='use a full-profile finite-field sample with this omega_F')
    ns=ap.parse_args()
    params=None
    if ns.omF is not None:
        params={k:3+7*i for i,k in enumerate(sorted(PARAMS))}
        params['omF']=ns.omF
        print('FULL SAMPLE',params,flush=True)
    R,rows=polynomials(ns.prime,ns.order,(1,3,5),params=params,level=ns.level)
    pol=[f for (name,j),f in rows.items() if ns.level==6 or not name.startswith('L6')]
    vs=R.names()
    src=singular.ring(ns.prime,vs)+'\n'+singular.ideal(pol,variables=vs,char=ns.prime)+'\n'
    src+='LIB "elim.lib"; ideal H=h; ideal GB; ideal GBb; ideal C=I; ideal E;\n'
    for k in range(8):
        src+='GB=std(C); E=C,h; GBb=std(E);\n'
        src+=singular.emit(f'c{k}','hilb(GB,2)')+'\n'+singular.emit(f'b{k}','hilb(GBb,2)')+'\n'
        src+=singular.emit(f'd{k}','dim(GB)')+'\n'+singular.emit(f'db{k}','dim(GBb)')+'\n'
        src+='C=quotient(C,H);\n'
    res=run_check(src)
    def hp(h,d):
        a=list(map(int,h.split(',')))
        if d=='2':return (sum(a),sum((1-j)*v for j,v in enumerate(a)))
        return sum(a) if d=='1' else 0
    print('h colon order, scheme Hilbert polynomial then boundary Hilbert polynomial')
    for k in range(8):print(k,hp(res[f'c{k}'],res[f'd{k}']),hp(res[f'b{k}'],res[f'db{k}']))

if __name__=='__main__': main()
