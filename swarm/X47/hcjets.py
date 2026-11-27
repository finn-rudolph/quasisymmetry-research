# Last updated 2026-11-27 06:20 by X47
"""Order tests on the formal simple-root chart, with the universal h^2 factor removed."""
import argparse
from pathlib import Path

from flint import fmpq, nmod_mpoly_ctx
from qslib import msolve, singular

from hthick import polynomial_data

P = 65521

def residue(q):
    return int(q.p) * pow(int(q.q), -1, P) % P

def slices(ctx, rows, freeze_z):
    keep = [0, 4, 5] if freeze_z is not None else [0, 1, 4, 5]
    names = ['x', 's', 'a'] if freeze_z is not None else ['x', 'z', 's', 'a']
    R = nmod_mpoly_ctx.get(tuple(names), P, ordering='degrevlex')
    C = []
    for f in rows:
        if freeze_z is not None:
            f = f.subs({'z':freeze_z})
        pairs = {}
        for m, c in f.terms():
            pairs.setdefault((int(m[3]), int(m[2])), {})[tuple(int(m[i]) for i in keep)] = residue(c)
        C.append({ij:R.from_dict(d) for ij,d in pairs.items()})
    return R, names, C

def strip_units(coeffs, guards):
    out = [v for v in coeffs]
    for f in guards:
        while any(out) and all(not v % f for v in out):
            out = [v/f if v else v for v in out]
    return out

def expand(R, rows, guards, depth):
    zero = R.constant(0)
    Wrow = rows[7]
    assert max(j for n,j in Wrow if n==0) == 1
    L = Wrow[0,1]
    d_w = max(j for n,j in Wrow)
    W = [-Wrow[0,0]]
    cache={}
    def coeff_power(j, n):
        if (j,n) not in cache:
            cache[j,n] = R.constant(int(not n)) if j==0 else sum(
                (W[i]*coeff_power(j-1,n-i) for i in range(min(n,len(W)-1)+1)), zero)
        return cache[j,n]
    def at(f, n, scale, omit_0=False):
        return sum((v*L**(scale+d_w*h-j)*coeff_power(j,n-h)
                    for (h,j),v in f.items() if h<=n and not(omit_0 and h==0)), zero)
    for n in range(1, depth+1):
        W.append(-at(Wrow,n,0,True))
        cache.clear()
    normal=[]
    for i, f in enumerate(rows):
        if i==7:continue
        d=max(j for _,j in f)
        coefficients=[at(f,k,d) for k in range(depth+1)]
        assert not coefficients[0] and not coefficients[1], (i,len(coefficients[0]),len(coefficients[1]))
        normal.append(strip_units(coefficients[2:], guards))
    return normal

def prepare(R, names, coefficients, guards, depth, outfile):
    weights={'x':3,'s':2,'a':2,'z':1}
    powers=[weights[name] for name in names]
    nv=len(names)
    vs=names+['iv','H']
    def get(m,iv,h):
        return tuple(int(b)*w for b,w in zip(m,powers))+(iv,h)
    rd=[]
    for row in coefficients:
        d={get(m,0,i):int(c) for i,g in enumerate(row) for m,c in g.terms()}
        if d:rd.append(d)
    guard=R.constant(1)
    for f in guards:guard*=f
    row={get(m,4,0):int(c) for m,c in guard.terms()}
    row[(0,)*(nv+2)]=-1
    rd.extend((row,{(0,)*(nv+1)+(depth-1,):1}))
    info=msolve.write_input(outfile,rd,P,vs,keep_unused=True)
    print('h^2 factored out, truncation h^%d, rows'% (depth+1),len(rd),'input',info.sha256,
          'row lengths',[len(d) for d in rd],flush=True)
    return vs

def main(a):
    src, strict = polynomial_data(a.hchart,a.depth)
    R, vs, data=slices(src,strict,a.z)
    gens=dict(zip(vs,R.gens()))
    s=gens['s']
    z=gens.get('z')
    guards=[s] if z is None else [s,z,8*z-1,24*z-1,32*z-1]
    if a.z is not None:
        assert residue(a.z)*(8*residue(a.z)-1)*(24*residue(a.z)-1)*(32*residue(a.z)-1)%P
    coefficients=expand(R,data,guards,a.depth)
    path=Path(a.out)
    names=prepare(R,vs,coefficients,guards,a.depth,path)
    if a.write_only:return
    ans=msolve.run_msolve(path,mode='g2',linalg=2,threads=4,max_pairs=300,timeout=a.seconds,max_rss_gb=a.gb)
    print('exact modular basis',ans.summary(),flush=True)
    assert ans.answer.ok
    sc=[singular.ring(P,names),'ideal B='+',\n'.join(ans.answer.basis)+';', 'attrib(B,"isSB",1);']
    for k in range(2,a.depth+1):
        sc.append(singular.emit(f'h{k}',f'reduce(H^{k-2},B)==0'))
    sc.extend((singular.emit('dim','dim(B)'),singular.emit('size','size(B)')))
    report=singular.run('\n'.join(sc),timeout=65,max_rss_gb=a.gb)
    print('original order answers',report.summary(),report.values if report.ok else report.reason,flush=True)
    if not report.ok:raise SystemExit(3)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('hchart');p.add_argument('out')
    p.add_argument('--z',type=fmpq);p.add_argument('--depth',type=int,default=4)
    p.add_argument('--seconds',type=int,default=100);p.add_argument('--gb',type=float,default=2.7)
    p.add_argument('--write-only',action='store_true')
    main(p.parse_args())
