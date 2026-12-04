"""Projective sections for the unrestricted invariant-shear fibres."""
import argparse
from pathlib import Path
from fractions import Fraction as Q
from flint import fmpq_mpoly_ctx,nmod_mpoly_ctx
from round_shear import HERE
from boundary_slice import section
from qslib import singular

def polynomials(p,cut=3,ratio=None):
    src=HERE.parent/'X79'/'scratch'/'shear_universal_q.in'
    if not src.is_file():src=HERE/'scratch'/'shear_universal_q.in'
    names,rows,_=section(src,p,cut)
    names=tuple(names[1:]) if ratio is None else tuple(names[1:-1])
    ctx=nmod_mpoly_ctx.get(names,p) if p else fmpq_mpoly_ctx.get(names)
    out=[]
    for f in rows:
        dd={}
        for e,c in f.to_dict().items():
            key=e[1:] if ratio is None else e[1:-1]
            value=int(c)
            if ratio is not None:
                rval=Q(ratio)
                if p:value=value*pow(rval.numerator*pow(rval.denominator,-1,p)%p,e[-1],p)%p
                else:
                    from flint import fmpq
                    value=fmpq(value)*fmpq(rval.numerator,rval.denominator)**e[-1]
            dd[key]=dd.get(key,0)+value
        out.append(ctx.from_dict(dd))
    return names,out

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--timeout',type=int,default=40)
    ap.add_argument('--cut',type=int,default=3)
    ap.add_argument('--ratio')
    ap.add_argument('--solver',choices=['std','slimgb','sba'],default='slimgb')
    ap.add_argument('--guard',action='store_true')
    ap.add_argument('--inspect',action='store_true')
    a=ap.parse_args()
    names,rows=polynomials(a.prime,a.cut,a.ratio)
    print('variables',names,'supports',[len(f) for f in rows],flush=True)
    if a.inspect:
        for f in rows[:2]:print(f)
        raise SystemExit(0)
    expr=singular.ideal(rows,variables=names,char=a.prime)
    use=names
    if a.guard:
        assert not a.ratio
        use=names+('zz',)
        expr+='\nI=I,zz*ell*(96*ell-7)-1;'
    cmd=singular.ring(a.prime,use)+'\n'+expr+f'\nideal G={a.solver}(I);\n'
    if a.ratio or a.guard:target='1'
    else:target='ell^8*(96*ell-7)^4'
    cmd+=singular.emit('test',f'reduce({target},G)')+'\n'
    ans=singular.run(cmd,timeout=a.timeout,max_rss_gb=1.45)
    if not ans.ok:
        print('UNFINISHED',ans.reason,ans.errors[:250],flush=True);raise SystemExit(3)
    print(ans.values,flush=True)
    if ans.values['test']!='0':
        print('UNFINISHED: target was not in the ideal',flush=True);raise SystemExit(3)
    print('PASS')
