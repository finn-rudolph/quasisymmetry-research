"""Non-reflected cubic resonance, imaginary exponent and imaginary strain ratio."""
import argparse
from even_exponent import build
from higher import setup
from pure_resultant import norm,clean

def system(n,p):
    names,rows,fields=build(n,p,asymmetric=True)
    raw,gens=setup(['h','s','ell','g','t','x'],p)
    ctx=gens[0].context();i=names.index('j')
    units=[gens[2],gens[3],gens[5],gens[5]-1,gens[4]]
    pol=[]
    for m,tag,y,f in rows:
        low=min(e[i] for e in f.monoms())
        assert all((e[i]-low)%2==0 for e in f.monoms())
        z=ctx.from_dict({e[:i]+((e[i]-low)//2,)+e[i+1:]:c for e,c in f.terms()})
        pol.append((m,tag,y,clean(z,units,p)))
    return pol,units

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=6);ap.add_argument('--prime',type=int,default=0)
    a=ap.parse_args();pol,units=system(a.n,a.prime)
    for m,k,y,f in pol:
        print(m,k,y,'degrees',f.degrees(),flush=True)
        if m<=4:print('degree-four row',f.factor(),flush=True)
    print('PASS')
