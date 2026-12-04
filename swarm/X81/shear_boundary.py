"""Leading terms at the only unresolved projective direction of the invariant conics."""
import argparse
from hodograph import context,generate
from pure_resultant import clean,norm,necessary_res

def main(n):
    names,T,_=context(0,None)
    _,_,cast=context(0,None)
    rows,_=generate(n,T,cast,verify=False)
    ctx=rows[0][2].context();vs=ctx.gens();b1,v0,b2,s1,x,y,e,g=vs
    # At infinity in v1,c the first conic has directions x=0 and y=−(B/A)x.
    # The former fails the second conic. The latter needs beta=0.
    slope=(7*e+71)/2
    bstar=(-2552*e**2*g+6665*e*g+1861*g+192*e+430)/176
    args=[bstar,*vs[1:]]
    units=[e,g,e+1]
    residuals=[]
    for m,j,f,_ in rows[2:]:
        high=max(k[4]+k[5] for k in f.monoms());hhh=ctx.constant(0)
        for d in range(high+1):
            lower=ctx.from_dict({k[:4]+(0,0)+k[6:]:v for k,v in f.terms() if k[4]+k[5]==high and k[5]==d})
            hhh+=lower*slope**d
        hhh=clean(hhh.compose(*args),units,0)
        print(m,j,'highest degree',high,'support size',len(hhh),'degrees',hhh.degrees(),flush=True)
        if hhh and len(hhh)<45:print('leading',hhh.factor(),flush=True)
        if hhh:residuals.append((m,j,high,hhh))
    for m,j,h,f in residuals:
        if f.is_constant() or all(c>0 for c in f.coeffs()) and not any(f.degrees()[:6]):
            print('PASS everywhere: higher obstruction degree',m,j,'bounds the line by',h,flush=True)
            return
    print('PASS computed leading polynomials; test their joint zero locus')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=13);a=ap.parse_args();main(a.n)
