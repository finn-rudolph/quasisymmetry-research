# Last updated 2026-11-27 08:01 by X47
"""Order probes for the 1/24 wall off its first-normal graph, eliminating r by the unit row 6."""
import argparse
from functools import reduce
from flint import fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx
from hcjets import P, residue, strip_units
from hcwall_thin import at24
from qslib import msolve, singular
from hregci import p_unit

def taylor(path,n,exact=False):
    src,rows,oldguards=at24(path,n,relative=False)
    assert len(rows)==17
    vs=('x','z','s','a')
    R=fmpq_mpoly_ctx.get(vs,ordering='degrevlex') if exact else nmod_mpoly_ctx.get(vs,P,ordering='degrevlex')
    x,z,s,a=R.gens()
    D=1152*z**2*s**2+640*z**3-48*z*s**2-48*z**2-s*a
    guards=[s,z,8*z-1,32*z-1,D]
    polys=[]
    for f in rows:
        by={}
        for (x0,z0,s0,a0,r,h),c in f.terms():
            by.setdefault((int(h),int(r)),{})[(x0,z0,s0,a0)]=c if exact else residue(c)
        polys.append({e:R.from_dict(d) for e,d in by.items()})
    row=polys[6];L=row[0,1];J=max(j for k,j in row if k>0)
    assert max(j for k,j in row if k==0)==1
    k=strip_units([L],guards)[0]
    assert k.is_constant()
    if exact:assert p_unit(k.leading_coefficient())
    zero=R.constant(0)
    values=[-row[0,0]]
    cache={}
    def power(j,k):
        if (j,k) not in cache:
            cache[j,k]=R.constant(int(k==0)) if j==0 else sum(
                (values[b]*power(j-1,k-b) for b in range(min(k,len(values)-1)+1)),zero)
        return cache[j,k]
    def at(f,k,d,omit=False):
        return sum((r*L**(d+J*u-v)*power(v,k-u) for (u,v),r in f.items() if u<=k and not(omit and u==0)),zero)
    for j in range(1,n+1):
        values.append(-at(row,j,0,True));cache.clear()
    fs=[]
    for i,f in enumerate(polys):
        if i==6:continue
        d=max(j for _,j in f)
        fs.append(strip_units([at(f,k,d) for k in range(n+1)],guards))
    return fs,guards,R

def deflate(fs,guards,exact=False):
    g=reduce(lambda a,b:a.gcd(b),(f[0] for f in fs if f[0]))
    gf=strip_units([g],guards)[0]
    co=[f[0]/gf if f[0] else f[0] for f in fs]
    pivots=[j for j,c in enumerate(co) if c and strip_units([c],guards)[0].is_constant()]
    print('initial common factor',len(gf),'unit generator indices',pivots,flush=True)
    if not pivots:return fs,0
    j=pivots[0]
    if exact:assert p_unit(strip_units([co[j]],guards)[0].leading_coefficient())
    base=fs[j]
    change=[base[:-1]]
    for i,f in enumerate(fs):
        if i==j:continue
        h=strip_units([co[j]*u-co[i]*v for u,v in zip(f[1:],base[1:])],guards)
        if any(h) and h not in change:change.append(h)
    return change,1

def run(a):
    fs,guards,R=taylor(a.normal,a.depth)
    fs,k=deflate(fs,guards)
    d=a.depth-k
    # Only the highest h coefficient is evaluated on the wall.
    zc=residue(fmpq(1,24))
    vs=['x','z','s','a','iv','H']
    def enc(m,h=0,iv=0):return (3*int(m[0]),int(m[1]),2*int(m[2]),2*int(m[3]),iv,h)
    polys=[]
    for f in fs:
        g={enc(m,h=j):int(c) for j,v in enumerate(f)
           for m,c in (v if j!=d else v.subs({'z':zc})).terms()}
        if g:polys.append(g)
    prod=R.constant(1)
    for f in guards:prod*=f
    g={enc(m,iv=4):int(c) for m,c in prod.terms()};g[(0,)*6]=-1
    polys.extend((g,{(0,0,0,0,0,d+1):1},{(0,1,0,0,0,d):24,(0,0,0,0,0,d):-1}))
    info=msolve.write_input(a.out,polys,P,vs,keep_unused=True)
    print('order originally',a.depth,'deflated order',d,'rows',len(polys),'sizes',list(map(len,polys)),
          'hash',info.sha256,flush=True)
    r=msolve.run_msolve(a.out,mode='g2',linalg=2,max_pairs=300,threads=4,timeout=a.seconds,max_rss_gb=a.gb)
    print(r.summary(),flush=True)
    if not r.answer.ok:raise SystemExit(3)
    sc=[singular.ring(P,vs),'ideal G='+',\n'.join(r.answer.basis)+';', 'attrib(G,"isSB",1);',
        singular.emit('T1',f'reduce(H^{d},G)==0'),singular.emit('dim','dim(G)')]
    a1=singular.run('\n'.join(sc),timeout=55,max_rss_gb=a.gb,cores='4-7')
    print(a1.summary(),a1.values if a1.ok else a1.reason,flush=True)
    assert a1.ok
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('normal');p.add_argument('out')
    p.add_argument('--depth',type=int,default=2);p.add_argument('--seconds',type=int,default=100);p.add_argument('--gb',type=float,default=2.7)
    run(p.parse_args())
