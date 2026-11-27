# Last updated 2026-11-26 22:38 by X45
"""Build residual wall systems in integral two-link coordinates at 65521."""
import sys
from pathlib import Path
import argparse
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve
from audit import load, parts, P, FREE, LAST, PIVOTS, LANE

sys.path.insert(0,str(LANE.parent/'M40'))
from m40_red import reduce_ff

def build():
    names,ctx,rows,om=load()
    v,F,kap,p3,p5,k0dg,k1d,cf=parts(names,ctx,rows,om)
    g,h,s=(v[n] for n in ('pg','ph','ps'))
    lo = [n for n in names if n.startswith('e') and int(n[1])<=5]
    short = [n for _,n in PIVOTS]
    selected = lo+short+['ph','ps']
    ix = [names.index(n) for n in selected]
    keep = set(ix)
    dst = nmod_mpoly_ctx.get(selected+['U','V'], P, Ordering.degrevlex)
    U,V = dst.gens()[-2:]
    def wall(f):
        return dst.from_dict({tuple(e[i] for i in ix)+(0,0):int(c.p)*pow(int(c.q),-1,P)%P
                              for e,c in f.to_dict().items() if all(not a or j in keep for j,a in enumerate(e))})
    def cmod(f):
        assert all(not a or names[i] in selected for e in f.monoms() for i,a in enumerate(e))
        return wall(f)
    eq9 = [wall(f) + (V if lab==LAST else 0) + U*cmod(cf(k1d(f),1))
           for lab,f in rows.items() if lab[0]<10]
    X = h*v['e3_1']+5*h*v['e3_2']-18*s*v['e3_0']-v['e3_3']
    slopes = [0,0,1200,-4800*(h+2*s),-400*cf(om)]
    eq10 = []
    for f, slope in zip(F,slopes):
        delta = kap*k0dg(f)-30*g*k1d(f)
        eq10.append(wall(f) + (V*cmod(cf(k0dg(f),1))-U*cmod(cf(delta,2)+slope*X))*pow(30,-1,P))
    # Fifth equation has in addition -2240*3600 hs*T/30, a unit coefficient of T.
    # Varying T eliminates exactly this single residue equation.
    return dst, eq9, eq10, cmod(kap), cmod(p5), U


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('directory',type=Path)
    ap.add_argument('--case',choices=['P','KU','KUV','PK','control'],nargs='+',default=['P','KU','KUV'])
    args=ap.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    ctx,eq9,eq10,kap,p5,U=build()
    gen=dict(zip(ctx.names(),ctx.gens()))
    for label in args.case:
        cuts={'P':[p5], 'PK':[p5], 'KU':[kap,U], 'KUV':[kap,U,gen['V']], 'control':[]}[label]
        polys=eq9+cuts+([] if label=='control' else eq10[:4])
        R=reduce_ff(polys,ctx,units=('ph','ps'),param_pivots=False,verbose=True)
        assert not R['guards']
        vs=R['used']
        assert 'ph' in vs and 'ps' in vs
        guard = gen['ph']*gen['ps']
        if label=='PK':
            # Recover the additional guard up to units of F_p[ph,ps,1/(ph ps)].
            from m40_red import _strip_units, _coeffs_in
            z = kap
            for var,num,pivot in R['elim']:
                i=list(ctx.names()).index(var)
                d=z.degrees()[i]
                if d:
                    z=sum(c*num**k*pivot**(d-k) for k,c in _coeffs_in(z,i,ctx).items())
                    z=_strip_units(z,[list(ctx.names()).index(n) for n in ('ph','ps')],ctx)
            print("guard after elimination",len(z),[n for n,d in zip(ctx.names(),z.degrees()) if d>0],"core",vs,flush=True)
            assert z and all(not d or n in vs for n,d in zip(ctx.names(),z.degrees()))
        for power in ([1] if label=='control' else [1,2]):
            imgs=[x if n in ('ph','ps') else x**power for n,x in gen.items()]
            fs=[f.compose(*imgs) for f in R['polys']]
            path=args.directory/f'{label}{power}.ms'
            out=msolve.write_input(path,fs,P,vs,guards=[guard]+([z.compose(*imgs)] if label=='PK' else []))
            print(label, power, out.sha256, out.nbytes, flush=True)

if __name__=='__main__':
    main()
