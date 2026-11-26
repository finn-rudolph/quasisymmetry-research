# Last updated 2026-11-26 18:32 by X43
"""Upper bound the jump slopes by intersecting with two ample hypersurfaces twice."""
import sys
from pathlib import Path
from flint import nmod_mpoly_ctx, nmod_poly
from qslib import msolve
from inputs import load_rows,digest

path, dest=Path(sys.argv[1]),Path(sys.argv[2]); dest.mkdir(parents=True,exist_ok=True)
p,rows=load_rows(path); assert p==65521
C=nmod_mpoly_ctx.get(['a','s','z','t'],p); a,s,z,t=C.gens(); one=C.constant(1); zero=C.constant(0)
W=[2,4,1,1,2]
def test(seed,chart,possible):
    a0=a if chart<2 else one
    s0=[s,one,zero][chart]; n0=one if chart==0 else zero
    # Monic equations of weighted degrees 2 and 4 in nr3 and a3 respectively.
    m0=seed*a0+(seed+2)*s0**2+(seed+3)*s0*n0+(2*seed+3)*n0**2
    v0=(seed+1)*a0**2+(2*seed+1)*a0*s0**2+(seed-2)*s0**4+(seed+5)*s0*n0**3+seed*n0**4
    xs=[a0,v0,s0,n0,m0]
    pol=[]
    for r in rows:
        D=max(sum(w*i for w,i in zip(W,e)) for hg,e in r)
        f=zero
        for ((ih,ig),e),c in r.items():
            if sum(w*i for w,i in zip(W,e))!=D: continue
            term=t**ih*(int(c)*pow(6,ig,p)%p)
            for x,i in zip(xs,e):
                if i: term=term*x**i
            f=f+term
        if f: pol.append(f.to_dict())
    pol.append((z*t*(8*t+6)*(t-3)-1).to_dict())
    if possible is not None: pol.append(sum((t**i*int(c) for i,c in enumerate(possible)),zero).to_dict())
    if chart>=1: pol.append(s.to_dict())
    if chart==2: pol.append(a.to_dict())
    fpath=dest/f'cut{seed}_{chart}.ms'
    msolve.write_input(str(fpath),pol,p,C.names())
    rr=msolve.run_msolve(str(fpath),mode='g2',elim=3,threads=2,linalg=2,timeout=350)
    if not rr.answer.ok:
        print('UNFINISHED',rr.summary(),flush=True); sys.exit(3)
    g=nmod_poly([],p)
    if rr.answer.is_unit: g=nmod_poly([1],p)
    else:
        for f in rr.answer.basis:
            terms=msolve.parse_polynomial(f,['a','s','z','t'])
            if any(any(e[:3]) for e in terms): continue
            dd={(e[-1],):c for e,c in terms.items()}
            part=nmod_poly([int(dd.get((i,),0)) for i in range(max(e[0] for e in dd)+1)],p)
            g=g.gcd(part)
    if not g: print('zero elimination ideal',flush=True);sys.exit(3)
    print('CUT',seed,chart,digest(fpath),'degree',g.degree(),'factor degrees',[(u.degree(),k) for u,k in g.factor()[1]],
          'sec',round(rr.seconds,2),flush=True)
    return g

possible=None
for seed in (5,11,19):
    product=nmod_poly([1],p)
    for i in range(3):
        product*=test(seed,i,possible)
    possible=product if possible is None else possible.gcd(product)
    print('joint candidates excluding guards and slope 3:',possible.degree(),flush=True)
    if possible.degree()==0: break
else: sys.exit(3)
