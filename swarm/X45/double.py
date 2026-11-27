# Last updated 2026-11-26 22:43 by X45
"""R1, compare bounds from four residues, five necessary functions, and actual witness prolongation."""
import argparse
from pathlib import Path
import sys
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve
from wzero import coefficients
from audit import load,parts,FREE,LANE,P
from wall import build
sys.path.insert(0,str(LANE.parent/'M40'))
from m40_red import reduce_ff,_coeffs_in,_strip_units

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('directory',type=Path)
    ap.add_argument('cases', nargs='+',choices=['mild','double','KU2nd','KP2nd','KUV2nd'])
    args=ap.parse_args()
    args.directory.mkdir(parents=True,exist_ok=True)
    names,ctx,rows,om=load()
    v,F,k,p3,p5,dk,dl,cf=parts(names,ctx,rows,om)
    w2=cf(coefficients()[2])
    for case in args.cases:
        if case in ('mild','double'):
            ns=[n for n in names if n!='pg' and (case=='double' or (n not in FREE and not n.startswith('e9')))]
            dst=nmod_mpoly_ctx.get(ns,P,Ordering.degrevlex)
            ix=[names.index(n) for n in ns]
            rm=[i for i in range(len(names)) if i not in ix]
            def proj(q):
                return dst.from_dict({tuple(e[i] for i in ix):int(c.p)*pow(int(c.q),-1,P)%P
                                      for e,c in q.to_dict().items() if all(not e[j] for j in rm)})
            base=[proj(f) for (n,m),f in rows.items() if case=='double' or n<10] + [proj(k)]
            if case=='mild': base.extend(map(proj,F))
            zz=proj(w2)
        else:
            dst, eq9, eq10, kap, fp5, U=build()
            ns=list(dst.names())
            base=eq9+eq10[:4]+[kap,fp5 if case=='KP2nd' else U]
            if case=='KUV2nd': base.append(dst.gens()[ns.index('V')])
            zz=dst.from_dict({tuple(e[names.index(n)] if n in names else 0 for n in ns):int(c.p)*pow(int(c.q),-1,P)%P for e,c in w2.to_dict().items()})
        var=dict(zip(ns,dst.gens()))
        R=reduce_ff(base,dst,units=('ph','ps'),param_pivots=False)
        assert not R['guards']
        for n,num,pv in R['elim']:
            j=ns.index(n); d=zz.degrees()[j]
            if d:
                zz=sum(c*num**t*pv**(d-t) for t,c in _coeffs_in(zz,j,dst).items())
                zz=_strip_units(zz,[ns.index('ph'),ns.index('ps')],dst)
        for tagged in (False,True):
            gg=[var['ph']*var['ps']]+([zz] if tagged else [])
            if tagged and not zz:
                print(case, 'W2 is identically zero after the unit substitutions')
                continue
            used=[n for i,n in enumerate(ns) if any(f.degrees()[i]>0 for f in R['polys']+gg)]
            for pw in (1,2):
                imgs=[a if n in ('ph','ps') else a**pw for n,a in var.items()]
                pp=[f.compose(*imgs) for f in R['polys']]
                gd=[f.compose(*imgs) for f in gg]
                file=args.directory/f'{case}{"W" if tagged else "A"}{pw}.ms'
                out=msolve.write_input(file,pp,P,used,guards=gd)
                print(file.name, out.sha256,out.nbytes,flush=True)

if __name__=='__main__': main()
