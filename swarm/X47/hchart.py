# Last updated 2026-11-26 23:56 by X47
"""Blow up the double root on the finite h-wall using b=s*g+16*z^2-2*z, with s,g units."""
import argparse,pickle
from pathlib import Path
from flint import fmpq
from qslib import singular
from edgeforms import build
from faces import chambers
from functools import reduce

def dimension(rows,names,guard,p=65521,details=True):
    sc=[singular.ring(p,names+['iv']),'option(redSB);',singular.ideal(rows,char=p),'ideal J=I,iv*('+guard+')-1;',
        'ideal B=std(J);',singular.emit('dim','dim(B)'),singular.emit('length','size(B)')]
    if details: sc.append(singular.emit('small','string(B[1])'))
    ans=singular.run('\n'.join(sc),timeout=90,max_rss_gb=2.6,cores='4-7')
    if not ans.ok:
        print(ans.summary(),flush=True); raise SystemExit(3)
    return ans.values

def transform(ctx,rows):
    x,z,w,h,s,b=ctx.gens()
    new=[]
    for f in rows:
        dg=int(f.degrees()[5])
        parts=[ctx.constant(0) for k in range(dg+1)]
        d=[{} for k in parts]
        for m,c in f.terms():
            d[int(m[5])][tuple(m[:5])+(0,)]=c
        was=sum((ctx.from_dict(v)*s**(dg-k)*(b-16*z*z+2*z)**k for k,v in enumerate(d)),ctx.constant(0))
        new.append(was)
    return new

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('core'); ap.add_argument('output')
    args=ap.parse_args()
    ns,ctx,rows=build(args.core)
    print('at h=0 off the double root',dimension([f.subs({'h':0}) for f in rows],['x','z','w','s','g'],'s*g*(s*g+16*z^2-2*z)'),flush=True)
    new=transform(ctx,rows)
    print('transformed exact rows',list(map(len,new)),flush=True)
    data=[{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()} for f in new]
    Path(args.output).write_bytes(pickle.dumps((ns,data)))
    for kind,a,b in chambers(data,3,5,1,1):
        face=[]
        for f in new:
            r=min(a*m[3]+b*m[5] for m in f.monoms())
            g=ctx.from_dict({m:c for m,c in f.terms() if a*m[3]+b*m[5]==r}).subs({'h':1})
            face.append(g)
        ans=dimension(face,['x','z','w','s','g'],'s*z*(8*z-1)*g')
        print('v(h),v(b)',kind,(a,b),'dim',ans['dim'],'basis',ans['length'],ans['small'][:450],flush=True)
