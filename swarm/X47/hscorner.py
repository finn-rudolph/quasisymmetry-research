# Last updated 2026-11-27 02:13 by X47
"""Cancel the initial h,s forms over the exact coefficient ring before testing the positive corner fan."""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd

from qslib import singular
from edgeforms import build
from faces import chambers

P = 65521

def clean(R, f):
    if not f:
        return f
    mon = min(m[3] for m in f.monoms()), min(m[4] for m in f.monoms())
    if any(mon):
        f = f / R.from_dict({(0, 0, 0, *mon, 0):1})
    return f

def polydata(f):
    return {tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()}

def leading(R, f, a, b):
    terms = list(f.terms())
    v = min(a*m[3]+b*m[4] for m,c in terms)
    return R.from_dict({m:c for m,c in terms if a*m[3]+b*m[4]==v})

def weight(w):
    return w.denominator, w.numerator

def directions(data, lower, upper):
    cuts = {Fraction(b,a) for _,a,b in chambers(data,3,4,1,1) if _ == 'ray'}
    inside = sorted(t for t in cuts if t > lower and (upper is None or t < upper))
    a = lower
    for b in inside:
        yield 'open', (a,b), Fraction(a.numerator+b.numerator,a.denominator+b.denominator)
        yield 'ray', (b,b), b
        a=b
    sample = Fraction(a.numerator+upper.numerator,a.denominator+upper.denominator) if upper is not None else Fraction(a.__ceil__()+1)
    yield 'open', (a,upper), sample

def cancel(R, fs, a, b, cap):
    candidates=sorted(((len(f),i,f,leading(R,f,a,b)) for i,f in enumerate(fs)),key=lambda x:x[0])
    new=[]
    for (_,i,f,F),(_,j,g,G) in combinations(candidates,2):
        d=F.gcd(G)
        U,V=G/d,F/d
        if len(U)*len(f)+len(V)*len(g)>cap:
            continue
        q=clean(R,U*f-V*g)
        if q and q not in fs+new:
            new.append(q)
    return new

def check(R, forms, a, b, controls):
    # At a positive valuation direction, scale h_init to 1. As always s_init and g_init must be nonzero.
    raw = [leading(R,f,a,b).subs({'h':1}) for f in forms]
    ps=[]
    for f in raw:
        s=min(m[4] for m in f.monoms())
        g=min(m[5] for m in f.monoms())
        f=f/R.from_dict({(0,0,0,0,s,g):1})
        lc=f.leading_coefficient()
        assert int(lc.q)%P
        # Scaling by a p-unit is legal. Otherwise retain the row without scaling.
        if int(lc.p)%P:
            f=f/lc
        if f not in ps:
            ps.append(f)
    vs=['x','z','w','s','g','i0']
    code=[singular.ring(P,vs),singular.ideal(ps,char=P),'ideal J=I,i0*s*g-1; ideal B=std(J);',
          singular.emit('dim','dim(B)'),singular.emit('size','size(B)'),singular.emit('first','string(B[1])')]
    if controls:
        for k,(label,Q) in enumerate([('z','z'),('z8','8*z-1'),('other','z*(8*z-1)')]):
            if label=='other':
                code += ['ring other='+str(P)+',(x,z,w,s,g,i0,i1),dp;', 'ideal T=imap(r,J),i1*('+Q+')-1;ideal B=std(T);',
                         singular.emit(label,'dim(B)')]
            else:
                code += ['ideal T=J,'+Q+';ideal V=std(T);',singular.emit(label,'dim(V)')]
    ans=singular.run('\n'.join(code),timeout=25,max_rss_gb=2.2,cores='4-7')
    return ans.values if ans.ok else { 'failure': ans.reason }

def corner(R, fs, cap, controls=True):
    fs=[clean(R,f) for f in fs if f]
    breaks=sorted({Fraction(b,a) for kind,a,b in chambers(list(map(polydata,fs)),3,4,1,1) if kind=='ray'})
    cells=[]
    for lower,upper in zip([Fraction(0)]+breaks,breaks+[None]):
        for kind,bounds,sample in directions([],lower,upper):
            cells.append((kind,bounds,sample))
        if upper is not None:
            cells.append(('ray',(upper,upper),upper))
    for kind,bounds,v in cells:
        a,b=weight(v)
        add=cancel(R,fs,a,b,cap)
        full=fs+add
        print('original',kind,tuple(map(str,bounds)),'new rows',len(add),flush=True)
        if kind=='ray':
            ds=[(kind,bounds,v)]
        else:
            ds=directions(list(map(polydata,full)),*bounds)
        for kind2,bb,v in ds:
            a,b=weight(v)
            r=check(R,full,a,b,controls)
            if 'first' in r:r['first']=r['first'][:230]
            print(kind2,tuple(map(str,bb)),'sample',str(v),r,flush=True)

def main(args):
    _,R,fs=build(args.core)
    corner(R,fs,args.terms)

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('core')
    parser.add_argument('--terms',type=int,default=26000)
    main(parser.parse_args())
