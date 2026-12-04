"""Projection in the non-Killing exponent for pure axis strains on every reflected field."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
from even_exp_pure import build
from pure_resultant import clean,norm,necessary_res
from higher import setup

def project(p,diag=False,ell0=None,n=7):
    names,rows,den=build(n,p,diag,ell0)
    ctx=rows[0][-1].context();d=dict(zip(names,ctx.gens()))
    units=[d['g'],d['x'],d['x']-1,d['v']]+([d['ell']] if 'ell' in d else [])+den
    fs=[clean(f,units,p) for _,_,_,f in rows]
    if not diag:
        for k in ('v','s'):
            z=d[k];i=names.index(k)
            f=next(f for f in fs if f.degrees()[i]==1 and clean(f.derivative(i),units,p).is_constant())
            a=f.derivative(i);b=z*a-f
            print('pivot',k,'denominator',a.factor(),flush=True)
            def sub(F):
                M=int(F.degrees()[i]);cc=[{} for _ in range(M+1)]
                for e,c in F.terms():cc[e[i]][e[:i]+(0,)+e[i+1:]]=c
                return clean(sum((ctx.from_dict(v)*b**j*a**(M-j) for j,v in enumerate(cc) if v),ctx.constant(0)),units,p)
            fs=[r for f in fs if (r:=sub(f))]
    return names,fs,units,d

def solve_shear(p,n):
    names,fs,un,d=project(p,n=n);i=names.index('x');j=names.index('g')
    print('shape e,g,x',[f.degrees()[:3] for f in fs],flush=True)
    ps=[];out=None
    for (a,F),(b,G) in combinations(enumerate(fs),2):
        H=clean(necessary_res(F,G,i),un,p)
        if not H:continue
        print('inner',a,b,H.degrees()[:2],flush=True)
        if not p and out is not None and out.degrees()[0]<=120:
            from shape_fibre import has_empty_fibres
            ps.append(H)
            if has_empty_fibres(out,ps,d['g'],fs):
                print('PASS unit all shear exponents');return True
            continue
        for f in ps[:3]:
            rr=clean(necessary_res(f,H,j),un+[d['ell']+1],p)
            if not rr:continue
            out=rr if out is None else norm(out.gcd(rr),p)
            print('outer',rr.degrees()[0],'gcd',out.degrees()[0],flush=True)
            if out.is_constant():print('PASS unit all shear exponents');return True
            if not p and out.degrees()[0]<=120:break
        ps.append(H)
    print('UNFINISHED',out.factor() if out is not None and out.degrees()[0]<100 else 'large',flush=True);return False

def generic_diag(p,n):
    names,fs,un,d=project(p,True,n=n);ctx=fs[0].context();vs=ctx.gens()
    raw,gs=setup(['x'],p);one=gs[0].context()
    lower=None;attain=False
    for i,f in enumerate(fs[1:],1):
        proj=clean(necessary_res(fs[0],f,names.index('v')),un,p)
        if not proj:continue
        a=list(vs);a[names.index('ell')]=ctx.constant(2);a[names.index('g')]=ctx.constant(3)
        z=proj.compose(*a)
        sx=one.from_dict({(e[names.index('x')],):c for e,c in z.terms()})
        high=int(proj.degrees()[names.index('x')])
        print('eliminant',i,'terms',len(proj),'X degrees universal / specialized',high,sx.degrees()[0],flush=True)
        attain|=high==sx.degrees()[0]
        if sx:lower=sx if lower is None else norm(lower.gcd(sx),p)
        if lower is not None and lower.is_constant() and attain:
            print('PASS generic diagonal: all exponents and pressure inputs at a generic Hessian');return True
    print('UNFINISHED',lower.factor() if lower is not None else 'none');return False
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('polar',choices=['shear','diag']);ap.add_argument('--n',type=int,default=7)
    ap.add_argument('--prime',type=int,default=0);a=ap.parse_args()
    if not (solve_shear if a.polar=='shear' else generic_diag)(a.prime,a.n):raise SystemExit(3)
