# Last updated 2026-11-27 00:13 by X47
"""Exact Newton fan of two moving parameters, integral core coordinates, third parameter a unit."""
import argparse
from fractions import Fraction
from itertools import combinations, product
from math import gcd
import hashlib
import pickle
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular

def hull(points):
    def chain(points):
        out = []
        for x,y in points:
            while len(out)>1:
                a,b = out[-2]
                c,d = out[-1]
                if (c-a)*(y-b) > (d-b)*(x-a):
                    break
                out.pop()
            out.append((x,y))
        return out
    ps = sorted(set(points))
    return chain(ps)[:-1]+chain(reversed(ps))[:-1] if len(ps)>1 else ps

def primitive(a,b):
    d = gcd(a,b)
    return (a//d,b//d)

def chambers(rows,i,j,si,sj):
    breaks = {Fraction(0),}
    for row in rows:
        poly = hull((si*int(m[i]),sj*int(m[j])) for m in row)
        for (x,y),(xx,yy) in zip(poly,poly[1:]+poly[:1]):
            if yy==y:
                continue
            slope = Fraction(int(x-xx),int(yy-y))
            if slope>0 and all(a+slope*b>=x+slope*y for a,b in poly):
                breaks.add(slope)
    breaks = sorted(breaks)
    for a,b in zip(breaks,breaks[1:]):
        yield ('cone', *primitive(a.denominator+b.denominator,a.numerator+b.numerator))
        yield ('ray',b.denominator,b.numerator)
    yield ('cone',1,breaks[-1].__ceil__()+1)

def test(rows, names, i,j,a,b, prime, first_parameter=3):
    # First moving parameter's initial coefficient can be set to 1 by a finite extension.
    keep = [k for k in range(len(names)) if k!=i]
    vs = [names[k] for k in keep]
    ctx = fmpq_mpoly_ctx.get(tuple(vs),ordering='degrevlex')
    gs = []
    for row in rows:
        low = min(a*m[i]+b*m[j] for m in row)
        d = {tuple(m[k] for k in keep):fmpq(*c) for m,c in row.items() if a*m[i]+b*m[j]==low}
        assert len(d)==sum(a*m[i]+b*m[j]==low for m in row)
        f = ctx.from_dict(d)
        # Both remaining parameter initials are nonzero. Divide their monomial content.
        e = [v if k>=first_parameter else 0 for k,v in zip(keep,f.term_content().monoms()[0])]
        f = f / ctx.from_dict({tuple(e):1})
        lc = f.leading_coefficient()
        assert int(lc.p) % prime and int(lc.q) % prime
        gs.append(f/lc)
    guard = '*'.join(names[k] for k in keep if k>=first_parameter)
    scr = [
           singular.ring(prime,vs+['iv']),singular.ideal(gs,char=prime),'ideal T=I,iv*('+guard+')-1;',
           'ideal B=std(T);',singular.emit('dim','dim(B)'),singular.emit('size','size(B)')]
    ans = singular.run('\n'.join(scr),timeout=75,cores='4-7',max_rss_gb=2)
    if not ans.ok:
        print(ans.summary(),flush=True)
        raise SystemExit(3)
    # One factored necessary equation, preferably the smallest after dividing invertible factors.
    f = min(gs,key=len)
    return ans.values, str(f.factor())[:350]

if __name__=='__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('core')
    ap.add_argument('--pairs',default='h:s,h:g1,s:g1')
    ap.add_argument('--signs',default='++,--,+-,-+')
    args = ap.parse_args()
    src=Path(args.core).read_bytes()
    data=pickle.loads(src)
    print('exact input',hashlib.sha256(src).hexdigest(),flush=True)
    for pair,sign in product(args.pairs.split(','),args.signs.split(',')):
        names=data['names']; rows=data['polys']
        i,j=[names.index(n) for n in pair.split(':')]
        si,sj=[1 if c=='+' else -1 for c in sign]
        for kind,a,b in chambers(rows,i,j,si,sj):
            result, form=test(rows,names,i,j,si*a,sj*b,65521)
            print(pair,sign,kind,(si*a,sj*b),result,form,flush=True)
