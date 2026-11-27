# Last updated 2026-11-27 08:02 by X47
"""Exact order-two graded coefficient rows on the r-pivot part of the wall 24."""
import argparse
from collections import defaultdict
from functools import reduce
import pickle
from pathlib import Path
from flint import nmod_mpoly_ctx
from qslib import singular

from h24runit import taylor,deflate
from hregci import integral,p_unit,remove,normal
from h32flat import describe

def build(a):
    fs,units,R=taylor(a.normal,1,exact=True)
    b,k=deflate(fs,units,exact=True)
    assert k==1 and all(len(f)==1 for f in b)
    raw=[f[0] for f in b]
    E=normal(raw[0],units)
    fs=[normal(f,units) for f in raw[1:] if f]
    fs=list({str(f):f for f in fs}.values())
    x,z,s,v=R.gens()
    D=E.derivative('x');C=E-D*x
    assert not D.degrees()[0] and not C.degrees()[0]
    assert all(integral(f) for f in raw+fs+[E,D,C])
    assert D.gcd(C).is_constant()
    d=max(int(f.degrees()[0]) for f in fs)
    def proj(f):
        parts={}
        for m,c in f.terms():parts.setdefault(int(m[0]),{})[(0,)+m[1:]]=c
        return sum((R.from_dict(row)*(-C)**j*D**(d-j) for j,row in parts.items()),R.constant(0))
    qs=[proj(f) for f in fs]
    groups=defaultdict(list)
    dprim=normal(D,units)
    for i,q in enumerate(qs):
        proj=normal(q,units+[dprim])
        groups[str(proj)].append(i)
        print('row',i,'projected factor',describe(proj),flush=True)
    print('projected groups',list(groups.values()),flush=True)
    G=reduce(lambda f,g:f.gcd(g),qs[1:])
    ratios=[q/G for q in qs[1:]]
    assert all(integral(q) for q in ratios)
    picks=[i+1 for i,q in enumerate(ratios) if q and remove(q,units).is_constant()
           and p_unit(remove(q,units).leading_coefficient())]
    print('second row-group pivots with unit quotients',picks,flush=True)
    assert picks
    j=picks[0]
    for i,q in enumerate(ratios,1):
        dif=ratios[j-1]*fs[i]-q*fs[j]
        cert=dif/E
        assert integral(cert)
    print('exact coefficient generators E, row 0, row',j,flush=True)
    at_p=nmod_mpoly_ctx.get(('z','s','a'),65521,ordering='degrevlex')
    def red(f):
        assert not f.degrees()[0]
        return at_p.from_dict({m[1:]:int(c.p)*pow(int(c.q),-1,65521)%65521 for m,c in f.terms()})
    u,v=[red(normal(qs[i],units+[dprim])) for i in (0,j)]
    gg=u.gcd(v)
    print('projected coprimality at p',gg,flush=True)
    assert gg.is_constant()
    g=R.constant(1)
    for f in units:g*=f
    names=['x','z','s','a','iv']
    sc=[singular.ring(65521,names),singular.ideal([E,fs[0],fs[j],D],char=65521),
        'ideal J=I,iv*('+singular.poly(g,char=65521)+')-1;ideal B=std(J);',
        singular.emit('dim','dim(B)'),singular.emit('size','size(B)'),singular.emit('length','vdim(B)')]
    ans=singular.run('\n'.join(sc),timeout=45,max_rss_gb=2.5,cores='4-7')
    print('x pivot zero',ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    assert ans.ok and int(ans.values['dim'])<=1
    if a.out:
        vals=lambda f:{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()}
        Path(a.out).write_bytes(pickle.dumps(([str(g) for g in R.gens()],[vals(f) for f in units],
                                            vals(E),[vals(f) for f in fs],[vals(f) for f in qs])))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('normal');p.add_argument('--out');build(p.parse_args())
