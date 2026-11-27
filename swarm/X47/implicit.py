# Last updated 2026-11-27 00:03 by X47
"""Exact lowest coefficients on the bounded simple-root branch of the blown-up h-variable."""
import argparse,pickle
from pathlib import Path
from hnormal import chart_rows
from qslib import msolve,singular

def split(f,ctx):
    by={}
    for m,c in f.terms():
        e=list(m); i,j=int(e[3]),int(e[2]);e[3]=e[2]=0
        by.setdefault((i,j),{})[tuple(e)]=c
    return {ij:ctx.from_dict(d) for ij,d in by.items()}

def leading(path,save):
    ns,ctx,fs=chart_rows(path,'finite')
    x,z,w,h,s,a=ctx.gens()
    polys=[split(f,ctx) for f in fs]
    pivot=polys[7]
    assert max(j for (k,j) in pivot if not k)==1
    J=max(j for k,j in pivot)
    L=pivot[0,1]; print('L',L.factor(),'J',J,flush=True)
    U=[-pivot[0,0]]
    powers={(0,0):ctx.constant(1)}
    def power(j,i):
        if (j,i) not in powers:
            if i==0: powers[j,i]=U[0]**j
            elif j==0: powers[j,i]=ctx.constant(0)
            else: powers[j,i]=sum((U[q]*power(j-1,i-q) for q in range(min(len(U)-1,i)+1)),ctx.constant(0))
        return powers[j,i]
    def coefficient(f,n,base,omit=False):
        v=ctx.constant(0)
        for (k,j),p in f.items():
            if k>n or (omit and k==0):continue
            v+=p*power(j,n-k)*L**(base+J*k-j)
        return v
    todo=set(range(len(fs)))-{7}
    rows=[]
    for n in range(9):
        if n:
            # In the omitted k=0 part only the linear term can contribute.  Its denominator is L.
            U.append(-coefficient(pivot,n,0,True))
            powers.clear();powers[0,0]=ctx.constant(1)
        print('coefficient',n,'unresolved rows',sorted(todo),'w numerator terms',len(U[-1]),flush=True)
        for i in sorted(todo):
            d=max(j for k,j in polys[i])
            v=coefficient(polys[i],n,d)
            if not v:continue
            for guard in (s,z,8*z-1,24*z-1,32*z-1):
                while not v%guard: v=v/guard
            v=v/v.leading_coefficient()
            rows.append(v);todo.remove(i)
            print('row',i,'order',n,'terms',len(v),'degrees',list(map(int,v.degrees())),flush=True)
        if not todo:break
    if todo: raise RuntimeError('series depth exhausted')
    names=['x','z','s','a']
    assert all(f.degrees()[2]==f.degrees()[3]==0 for f in rows)
    ds=[{tuple(int(m[i]) for i in (0,1,4,5)):(int(c.p),int(c.q)) for m,c in f.terms()} for f in rows]
    Path(save).write_bytes(pickle.dumps((names,ds)))

def test(path,dest):
    ns,ds=pickle.loads(Path(path).read_bytes())
    p=65521;vs=['x','a','s','z','iv']
    def mon(m):
        x,z,s,a=m
        return (4*x,2*a,2*s,z,0)
    rows=[{mon(m):n*pow(d,-1,p)%p for m,(n,d) in f.items()} for f in ds]
    from flint import fmpz_poly
    z=fmpz_poly([0,1])
    gu=z*(8*z-1)*(24*z-1)*(32*z-1)
    guard={(0,0,2,i,4):int(c)%p for i,c in enumerate(gu.coeffs()) if c}
    guard[(0,)*5]=-1;rows.append(guard)
    info=msolve.write_input(dest,rows,p,vs,keep_unused=True)
    ans=msolve.run_msolve(dest,mode='g2',threads=4,linalg=2,max_pairs=300,timeout=120,max_rss_gb=2.6)
    print('input',info.sha256,ans.summary(),flush=True)
    if not ans.answer.ok:raise SystemExit(3)
    if not ans.answer.is_unit:
        b=ans.answer.basis
        print('shortest basis elements',sorted(b,key=len)[:8],flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('chart');ap.add_argument('rows');ap.add_argument('ms')
    a=ap.parse_args();leading(a.chart,a.rows);test(a.rows,a.ms)
