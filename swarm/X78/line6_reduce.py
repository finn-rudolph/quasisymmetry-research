"""Exact guard-unit reductions of the SL pencil equations; all operations are reversible on the guard."""
import argparse
from pathlib import Path
from random import Random
from flint import nmod_mpoly_ctx
from qslib import msolve

HERE=Path(__file__).resolve().parent
NAMES=('a','u','v','e','y')
LABELS=('X','U','V','L','Psi','Nu','Nv')

def originals(p):
    path=HERE/'scratch'/f'line_pencil_{p}_79231_p78361_Psi_Nu_Nv_g4.in'
    lines=path.read_text().strip().splitlines()
    R=nmod_mpoly_ctx.get(NAMES,modulus=p,ordering='degrevlex')
    polys={k:R.from_dict(msolve.parse_polynomial(l.rstrip(','),NAMES)) for k,l in zip(LABELS,lines[2:])}
    kw=Random(79231);root=kw.randrange(1,65000);slope=kw.randrange(1,65000)
    gs=list(R.gens());a=gs[0];t=7633;h=21788
    y0=R.constant(0);yr=R.constant(root)
    gA=(h-a*a)*pow(2*t,-1,p)
    gB=root+((a+t)**2-h)*pow(2*t*slope,-1,p)
    return R,polys,gs,[('c',y0),('d',yr),('Da',gA),('Db',gB)]

def stats(f):return (f.total_degree(),len(f))

def run(p):
    R,polys,gs,divisors=originals(p);y=gs[-1]
    def red(f,basis):
        # Use the actual rational ideal operation r=f-h*q over the finite field.
        # Each single row may require several passes when an earlier pivot becomes applicable.
        for _ in range(4):
            initial=f
            for b in basis:
                if b and b.total_degree()<=f.total_degree():
                    f=f%b
                    if not f:return f
            if f==initial:break
        return f
    def unit_reduce(f,basis,div):
        label,point=div; var=y-point;env=gs[:-1]+[point]
        rest=f.compose(*env)
        correction=R.constant(0)
        if rest:
            for b in basis:
                h=b.compose(*env)
                if not h:continue
                q,rr=divmod(rest,h)
                if q:
                    correction+=q*b;rest=rr
                if not rest:break
            if rest:return None
        q,r=divmod(f-correction,var)
        assert not r
        return q
    chosen={};baseline={k:stats(v) for k,v in polys.items()}
    for name in ('X','L','U','V','Psi','Nu','Nv'):
        f=polys[name];others=list(chosen.values())
        trail=[]
        for it in range(16):
            candidates=[(f,'keep'),(red(f,others),'remainder')]
            for div in divisors:
                z=unit_reduce(f,others,div)
                if z is not None:candidates.extend([(z,'divide '+div[0]),(red(z,others),'reduce/divide '+div[0])])
            h,tag=min(candidates,key=lambda item:stats(item[0]))
            if stats(h)>=stats(f):break
            f=h;trail.append(tag)
        chosen[name]=f
        print(name,baseline[name],'to',stats(f),trail,flush=True)
    # A cheap constant change of basis sometimes exposes lower-leading polarizations.
    for k1,k2 in [('U','V'),('Nu','Nv')]:
        f,h=polys[k1],polys[k2]
        for label,point in divisors:
            a=f.compose(*(gs[:-1]+[point]));b=h.compose(*(gs[:-1]+[point]))
            if not a or not b:continue
            g=a.gcd(b)
            print('boundary',label,k1,k2,'restricted degrees/terms',stats(a),stats(b),'gcd',stats(g),flush=True)
    return chosen

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('prime',type=int,default=65537,nargs='?')
    run(ap.parse_args().prime)
