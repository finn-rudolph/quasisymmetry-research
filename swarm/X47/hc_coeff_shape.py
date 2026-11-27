# Last updated 2026-11-27 06:29 by X47
"""Read the projection degree and squarefree shape of the order-four coefficient fibres."""
import argparse
from flint import fmpq, nmod_poly
from hc_t2fiber import data
from qslib import msolve, singular

def run(args):
    for p in args.primes:
        for z in args.z:
            rows,g=data(args.coefficients,z)
            ring1=singular.ring(p,['s','a','iv'],name='rr')
            scr=[ring1,singular.ideal(rows,char=p), 'ideal I0=I,iv*('+singular.poly(g,char=p)+')-1;',
                 'option(redSB);ideal B=std(I0);',
                 singular.emit('dim','dim(B)'),singular.emit('vdim','vdim(B)'),singular.emit('basis_size','size(B)'),
                 f'ring rl={p},(iv,a,s),lp;ideal C=fglm(rr,B);',singular.emit('lex_first','string(C[1])'),
                 singular.emit('lex_count','size(C)')]
            ans=singular.run('\n'.join(scr),timeout=10,max_rss_gb=0.3,cores='4-7')
            print('z',z,'p',p,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
            if not ans.ok:continue
            d=msolve.parse_polynomial(ans.values['lex_first'],['s'])
            pol=nmod_poly([0],p)
            for e,c in d.items():pol[e[0]]=int(c)%p
            print('s degrees and multiplicities',[(f.degree(),m) for f,m in pol.factor()[1]],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('coefficients')
    p.add_argument('--primes',type=int,nargs='+',default=[65521]);p.add_argument('--z',type=fmpq,nargs='+',default=[fmpq(13),fmpq(17)])
    run(p.parse_args())
