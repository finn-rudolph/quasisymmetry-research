# Last updated 2026-11-27 02:10 by X47
"""Three-coordinate initial fan at the two remaining finite (h,s)-corner centres."""
import argparse
from fractions import Fraction
from functools import reduce
from hashlib import sha256

from flint import fmpq, fmpq_mpoly_ctx
from qslib import singular
from edgeforms import build
from faces import chambers
from hscorner import clean, cancel, polydata
from triple import fan, dot

P=65521

def group(rows):
    result=[]
    for f in rows:
        d={}
        for m,c in f.terms():
            x,z,w,h,s,g=map(int,m)
            d.setdefault((h,s,z),[]).append(((x,w,s,z,g),c))
        result.append(d)
    return result

def initials(rows, wt, R, guard, cache):
    equations=[]
    for row in rows:
        orders={m:dot(m,wt) for m in row}
        v=min(orders.values())
        terms=[term for m,weight in orders.items() if weight==v for term in row[m]]
        f=R.from_dict(dict(terms))
        assert len(f)==len(terms)
        _,_,s,z,g=f.term_content().monoms()[0]
        f=f/R.from_dict({(0,0,s,z if guard else 0,g):1})
        lc=f.leading_coefficient()
        assert int(lc.q)%P
        if int(lc.p)%P:
            f=f/lc
            if f.is_constant():return '-1','constant'
        equations.append(f)
    unique=list(dict.fromkeys(map(str,equations)))
    key=tuple(sorted(unique))
    if key not in cache:
        vs=['x','w','s','Z','g','iv']
        extra='*Z' if guard else ''
        sc=[singular.ring(P,vs),singular.ideal(equations,char=P),f'ideal J=I,iv*s*g{extra}-1;ideal B=std(J);',
            singular.emit('dim','dim(B)'),singular.emit('size','size(B)'),
            singular.emit('boundary','string(B)')]
        ans=singular.run('\n'.join(sc),timeout=20,max_rss_gb=2.1,cores='4-7')
        if ans.ok:
            # Z is unused on the exact section so it contributes one free coordinate there.
            dim=int(ans.values['dim'])
            if dim>=0 and not guard:dim-=1
            cache[key]=(str(dim),ans.values['boundary'][:260])
        else:cache[key]=('unfinished',ans.reason)
    return cache[key]

def launch(args):
    _,R,rows=build(args.core)
    box=fmpq_mpoly_ctx.get(('x','w','s','Z','g'),ordering='degrevlex')
    x,z,w,h,s,g=R.gens()
    for centre in args.centre:
        c=fmpq(centre)
        shifted=[f.compose(x,z+c,w,h,s,g) for f in rows]
        initial=group(shifted)
        dirs,regions=fan(initial,(1,1,1))
        cache={};counts={}
        print('centre',centre,'regions',len(regions),'cones',len(dirs),flush=True)
        for vals,(d,endpoints) in sorted(dirs.items(),key=lambda a:(a[1][0],a[0])):
            dim,lead=initials(initial,vals,box,True,cache)
            counts[dim]=counts.get(dim,0)+1
            print('normal',d,vals,endpoints,dim,lead,flush=True)
        print('counts',centre,counts,flush=True)
        zero=[clean(R,q) for f in shifted if (q:=f.subs({'z':0}))]
        for kind,a,b in chambers(list(map(polydata,zero)),3,4,1,1):
            extra=cancel(R,zero,a,b,26000)
            dim,lead=initials(group(zero+extra),(a,b,0),box,False,{})
            print('exact section representative',kind,(a,b),dim,lead,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('core')
    p.add_argument('--centre',action='append',default=[])
    launch(p.parse_args())
