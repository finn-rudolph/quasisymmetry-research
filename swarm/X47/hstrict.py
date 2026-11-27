# Last updated 2026-11-27 00:00 by X47
"""Leading coefficients after the ordinary blow-up of (h,b), b=s*g1+16*z²-2*z."""
import argparse
from functools import reduce
from structure import polynomials
from hchart import dimension
from flint import fmpq
def strict(ctx,rows,chart):
    polys=[]
    for row in rows:
        order=min(m[3]+m[5] for m in row.monoms())
        d={}
        for m,c in row.terms():
            e=list(m)
            e[3 if chart=='finite' else 5]=m[3]+m[5]-order
            d[tuple(e)]=c
        polys.append(ctx.from_dict(d))
    return polys

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('input');a=ap.parse_args()
    names,ctx,rows=polynomials(a.input)
    for chart in ['finite','pole']:
        fs=strict(ctx,rows,chart)
        small='h' if chart=='finite' else 'g'
        face=[f.subs({small:0}) for f in fs]
        common=reduce(lambda a,b:a.gcd(b),face)
        print(chart,'gcd',str(common.factor())[:1100],flush=True)
        print('smallest face row',str(min(face,key=len).factor())[:1200],flush=True)
        if chart=='pole':
            # Further localize at the only surviving centre v(h/b)>0, z=1/24 mod v.
            fs=[f.compose(*[g+fmpq(1,24) if str(g)=='z' else g for g in ctx.gens()]) for f in fs]
            # Normal degree in h=c=h/b, g=b, z=z_old-1/24. One leading polynomial per exact row.
            lead=[]
            for f in fs:
                v=min(m[1]+m[3]+m[5] for m in f.monoms())
                lead.append(ctx.from_dict({m:c for m,c in f.terms() if m[1]+m[3]+m[5]==v}))
            for i,f in enumerate(lead):
                if i in (0,4,7,10,13,16): print('tangent',i,len(f),str(f.factor())[:600],flush=True)
