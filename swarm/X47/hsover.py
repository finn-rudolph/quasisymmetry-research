# Last updated 2026-11-27 02:12 by X47
"""First strict transform for v(s)<v(h), rescaling z-centre by s and absorbing sg+16z²-2z."""
import argparse
from collections import Counter
from fractions import Fraction
from functools import reduce
from flint import fmpq, fmpq_mpoly_ctx
from hszfan import initials, group
from edgeforms import build
from triple import fan
from faces import chambers
from hscorner import polydata, directions, cancel

def main(args):
    _,R,rows=build(args.core)
    box=fmpq_mpoly_ctx.get(('x','w','s','Z','g'),ordering='degrevlex')
    x,Z,w,H,s,b=R.gens()
    for root in ('0','1/8'):
        c=fmpq(root)
        vals=(x,c+s*Z,w,s*H,s,b+(2-32*c)*Z-16*s*Z**2)
        # New names in the original ring are x,Z,w,H,s,b, with Z a unit, H,s,b small.
        fs=[]
        for f in sorted(rows,key=len)[:args.rows]:
            q=f.compose(*vals)
            exps=(min(m[i] for m in q.monoms()) if i in (3,4) else 0 for i in range(6))
            fs.append(q/R.from_dict({tuple(exps):1}))
        print('centre',root,'transformed exact row sizes',list(map(len,fs)),flush=True)
        # hszfan scaling expects names x0,small3,w0,small1,small2,unit, so swap Z with b.
        fs=[f.compose(x,b,w,H,s,Z) for f in fs]
        data=group(fs)
        ds,regions=fan(data,(1,1,1))
        cache={};counts=Counter()
        for v,(d,gens) in sorted(ds.items()):
            dim,lead=initials(data,v,box,True,cache)
            counts[dim]+=1
            print('nonzero b',root,'dim cone',d,'weight',v,'generators',gens,'boundary',dim,lead[:180],flush=True)
        print('counts',root,dict(counts),flush=True)
        zs=[q for f in fs if (q:=f.subs({'z':0}))]
        cuts=sorted({Fraction(b,a) for k,a,b in chambers(list(map(polydata,zs)),3,4,1,1) if k=='ray'})
        cells=[]
        for lo,hi in zip([Fraction(0)]+cuts,cuts+[None]):
            cells.extend(directions([],lo,hi))
            if hi is not None:cells.append(('ray',(hi,hi),hi))
        for kind,(lo,hi),v in cells:
            plus=cancel(R,zs,v.denominator,v.numerator,18000)
            allrows=zs+plus
            refined=[(kind,(lo,hi),v)] if kind=='ray' else directions(list(map(polydata,allrows)),lo,hi)
            for kind,(lo,hi),v in refined:
                dim,lead=initials(group(allrows),(v.denominator,v.numerator,0),box,False,{})
                print('exact b=0',root,kind,(str(lo),str(hi)),str(v),dim,lead[:180],flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('core')
    ap.add_argument('--rows',type=int,default=6)
    main(ap.parse_args())
