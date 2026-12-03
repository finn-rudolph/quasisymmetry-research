"""Weighted linear sections of the universal projective boundary.

After s2=g*c all initials lose their strength dependence. Cut f4 and c by
two weighted forms in (f3,v0,s1,v1); an empty remaining projective scheme
proves the upper bound two on the affine cone dimension.
"""

import argparse
from pathlib import Path

from flint import fmpz_mpoly_ctx,nmod_mpoly_ctx

from projective import wt
from qslib import msolve,singular


def section(path,p,cut):
    src=msolve.parse_input(Path(path).read_text())
    assert src.char==0 and src.report.ok
    names=('x','y','u','v','ell')
    ctx=nmod_mpoly_ctx.get(names,p) if p else fmpz_mpoly_ctx.get(names)
    x,y,u,v,l=ctx.gens()
    if cut==1:
        F=x*x+2*y*y+u
        C=v+(x+y)**3
    elif cut==2:
        F=2*x*x+y*y-u
        C=2*v+x**3-3*y**3+x*u
    else:
        # x denotes the surviving degree-one datum, y=f4, u=s1, v=v1.
        # Cut the other degree-one datum to zero, and c=x^3.
        F=y
        C=x**3
    polys=[];degrees=[]
    for f in src.polys:
        d=max(map(wt,f));degrees.append(d)
        groups={}
        for e,coef in f.items():
            if wt(e)!=d:continue
            assert (e[5],e[7]) in ((0,1),(1,0))
            # Factor out g after s2=g*c, then set g=1.
            if cut>=3:
                skip=0 if cut==3 else 1
                if e[skip]:continue
                key=(0,e[5]);exps=(e[1-skip],e[2],e[3],e[4],e[6])
            else:
                key=(e[2],e[5]);exps=(e[0],e[1],e[3],e[4],e[6])
            group=groups.setdefault(key,{})
            group[exps]=int(coef)%p if p else int(coef)
        out=sum((ctx.from_dict(terms)*F**i*C**j for (i,j),terms in groups.items()),ctx.constant(0))
        ell_power=int(out.term_content().degrees()[-1])
        polys.append(out//l**ell_power)
    return names,polys,degrees


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--input',default='swarm/X79/scratch/shear_universal_q.in')
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--cut',type=int,default=1)
    ap.add_argument('--ratio',type=int)
    ap.add_argument('--chart',choices=['x','y','u','v'])
    ap.add_argument('--timeout',type=int,default=8)
    ap.add_argument('--elimination',action='store_true')
    ap.add_argument('--verify-three', action='store_true',
                    help='verify all charts of f3=v0=s2=0 over Q[ell,1/ell]')
    args=ap.parse_args()
    p=args.prime;names,polys,degrees=section(args.input,p,args.cut)
    print('weights x,y,u,v',[1,1,2,3] if args.cut<=2 else [1,2,2,3],
          'degrees',degrees,'terms',[len(q) for q in polys],flush=True)
    if args.verify_three:
        assert p==0 and args.cut==3 and args.ratio is None and args.chart is None
        ring=singular.ring(0,names,order='(dp(4),dp(1))')
        eqs=singular.ideal(polys,char=0)
        for i,expect in [(1,'ell'),(2,'ell^2'),(3,'1')]:
            extra=','.join(list(names[:i])+[names[i]+'-1'])
            script=ring+'\n'+eqs+'\nideal J=I,'+extra+'; ideal G=std(J);\n'+singular.emit('first','G[1]')
            ans=singular.run(script,timeout=args.timeout,max_rss_gb=2)
            assert ans.ok,ans.reason
            assert ans.values['first']==expect,ans.values
            print('Q chart',extra,'contains',expect,flush=True)
        print('PASS: f3=v0=s2=0 intersects the weighted initial cone only at its vertex for all ell*g!=0.')
        return 0
    ring=singular.ring(p,names,order='(dp(4),dp(1))' if args.elimination else 'dp')
    eqs=singular.ideal(polys,char=p)
    extra=[]
    if args.ratio is not None:extra.append('ell-('+str(args.ratio)+')')
    if args.chart:
        k=names.index(args.chart)
        extra+=list(names[:k])+[args.chart+'-1']
    add=','+','.join(extra) if extra else ''
    src=ring+'\n'+eqs+'\nideal J=I'+add+'; ideal G=std(J);\n'
    src+=singular.emit('dim','dim(G)')+singular.emit('sample','G[1]')
    ans=singular.run(src,timeout=args.timeout,max_rss_gb=2)
    if not ans.ok:
        print('UNFINISHED',ans.reason,flush=True);return 3
    print('dimension',ans.values['dim'],'first',ans.values['sample'][:1000],flush=True)
    return 0


if __name__=='__main__':raise SystemExit(main())
