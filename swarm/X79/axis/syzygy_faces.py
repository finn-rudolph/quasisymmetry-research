"""Projective boundary after lifting leading-form syzygies.

If leading forms H,K have common factor G, (K/G)F-(H/G)J is an affine
ideal consequence of smaller weighted degree. Its leading form may remove
components of the unsaturated homogenized equations at infinity.
"""

import argparse
import itertools
from pathlib import Path

from flint import nmod_mpoly_ctx

from qslib import msolve,singular


def form(poly,w):
    terms=poly.to_dict()
    degree=max(sum(x*y for x,y in zip(e,w)) for e in terms)
    return degree,poly.context().from_dict({e:c for e,c in terms.items() if sum(x*y for x,y in zip(e,w))==degree})


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--input',default='swarm/X79/scratch/shear_fixed_q.in')
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--weights',default='1,1,2,2,3,3')
    ap.add_argument('--fixed',default='')
    ap.add_argument('--rounds',type=int,default=1)
    ap.add_argument('--cap',type=int,default=34)
    ap.add_argument('--chart',default=None)
    ap.add_argument('--timeout',type=int,default=10)
    args=ap.parse_args()
    src=msolve.parse_input(Path(args.input).read_text())
    assert src.char==0 and src.report.ok
    p=args.prime
    fixed={s.split('=')[0]:int(s.split('=')[1]) for s in args.fixed.split(',') if s}
    names=tuple(s for s in src.variables if s not in fixed)
    unknowns=[src.variables.index(s) for s in names]
    constants={src.variables.index(s):v for s,v in fixed.items()}
    allw=tuple(map(int,args.weights.split(',')))
    w=tuple(allw[i] for i in unknowns)
    ctx=nmod_mpoly_ctx.get(names,p)
    data=[]
    for poly in src.polys:
        coeff={}
        for e,c in poly.items():
            ee=tuple(e[i] for i in unknowns)
            v=int(c)%p
            for i,q in constants.items():v=v*pow(q,e[i],p)%p
            coeff[ee]=(coeff.get(ee,0)+v)%p
        f=ctx.from_dict(coeff)
        d,H=form(f,w)
        data.append((f,d,H))
    base=len(data)
    prev=0
    for r in range(args.rounds+1):
        print('round',r,'count',len(data),'weights',w,'chart',args.chart,flush=True)
        ring=singular.ring(p,names)
        input_ideal=singular.ideal([h for f,d,h in data],char=p)
        charts=(args.chart.split(',') if args.chart else [])
        extra=','+','.join(s+'-1' for s in charts) if charts else ''
        script=ring+'\n'+input_ideal+'\nideal J=I'+extra+'; ideal G=std(J);\n'
        result=singular.run(script+singular.emit('dimension','dim(G)')+singular.emit('first','G[1]')+
                            singular.emit('size','size(G)'),timeout=args.timeout,max_rss_gb=2)
        if not result.ok:
            print('UNFINISHED',result.reason,flush=True);return 3
        print('dimension',result.values['dimension'],'basis size',result.values['size'],
              'unit',result.values['first']=='1',flush=True)
        if result.values['first']=='1' or r==args.rounds:
            break
        stop=len(data)
        nxt=[]
        for i,j in itertools.combinations(range(stop),2):
            if j<prev or i>=base:
                continue
            f,d,h=data[i]; z,e,k=data[j]
            g=h.gcd(k)
            if g.is_constant():
                continue
            gd,_=form(g,w)
            if d+e-gd-1>args.cap:
                continue
            new=(k//g)*f-(h//g)*z
            if not new:continue
            newd,H=form(new,w)
            assert newd<=d+e-gd-1
            nxt.append((new,newd,H))
        if not nxt:break
        print('new degrees',sorted({d for f,d,h in nxt}),flush=True)
        data.extend(nxt);prev=stop
    return 0


if __name__=='__main__':raise SystemExit(main())
