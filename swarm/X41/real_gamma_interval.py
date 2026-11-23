# Last updated 2026-11-22 21:38 by X41 (Codex)
"""Exact rational contraction boxes around numerical four-core candidates."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from fractions import Fraction
import mpmath as mp
from flint import fmpq,fmpq_mat,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent
def qstr(x):
    f=Fraction(str(x));return fmpq(f.numerator,f.denominator)
def iadd(a,b):return (a[0]+b[0],a[1]+b[1])
def imul(a,b):
    vals=[x*y for x in a for y in b];return (min(vals),max(vals))
def ineg(a):return (-a[1],-a[0])
def mag(a):return max(abs(a[0]),abs(a[1]))
def ieval(f,box):
    bounds=[max(m[j] for m in f) for j in range(4)];powers=[]
    for j,n in enumerate(bounds):
        row=[(fmpq(1),fmpq(1))]
        for k in range(n):row.append(imul(row[-1],box[j]))
        powers.append(row)
    ans=(fmpq(0),fmpq(0))
    for m,c in f.items():
        term=(c,c)
        for j,e in enumerate(m):term=imul(term,powers[j][e])
        ans=iadd(ans,term)
    return ans
def meval(f,x):
    return sum(mp.mpf(int(c.numerator))/int(c.denominator)*mp.fprod(x[j]**e for j,e in enumerate(m)) for m,c in f.items())
def main():
    start=time.monotonic();mp.mp.dps=110
    source=HERE/'runs/scaled_conditional.json';d=json.loads(source.read_text())
    ctx=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    polys=[{tuple(map(int,m)):c for m,c in parse(d['rows'][i]['poly'],ctx,d['names']).to_dict().items()} for i in (0,1,6,12)]
    ksource=HERE/'runs/scaled_offset_short.json.gz'
    kd=json.loads(gzip.decompress(ksource.read_bytes()))
    K={tuple(map(int,m)):c for m,c in parse(kd['K'],ctx,d['names']).to_dict().items()}
    jac=[[{tuple(e-int(k==j) for k,e in enumerate(m)):c*m[j] for m,c in f.items() if m[j]} for j in range(4)] for f in polys]
    seeds=json.loads((HERE/'runs/real_gamma_probe.json').read_text())['solutions'];records=[]
    for index,seed in enumerate(seeds):
        func=lambda *x:mp.matrix([meval(f,x) for f in polys])
        J=lambda *x:mp.matrix([[meval(f,x) for f in row] for row in jac])
        sol=mp.findroot(func,tuple(map(mp.mpf,seed['A_B_r_z'])),J=J,tol=mp.mpf('1e-100'),maxsteps=30)
        center=[qstr(mp.nstr(x,85)) for x in sol]
        radii=[max(fmpq(1),abs(x))*fmpq(1,10**45) for x in center]
        box=[(x-r,x+r) for x,r in zip(center,radii)]
        inv=J(*sol)**-1;C=[[qstr(mp.nstr(inv[i,j],85)) for j in range(4)] for i in range(4)]
        assert fmpq_mat(C).det()!=0
        F0=[ieval(f,[(x,x) for x in center])[0] for f in polys]
        Jbox=[[ieval(f,box) for f in row] for row in jac]
        contraction=[];images=[]
        for i in range(4):
            correction=sum((C[i][j]*F0[j] for j in range(4)),fmpq(0))
            bound=fmpq(0)
            for j in range(4):
                v=(fmpq(int(i==j)),fmpq(int(i==j)))
                for k in range(4):v=iadd(v,ineg(imul((C[i][k],C[i][k]),Jbox[k][j])))
                bound+=mag(v)*radii[j]
            ratio=bound/radii[i];image=(abs(correction)+bound)/radii[i]
            assert ratio<1 and image<1
            contraction.append(str(ratio));images.append(str(image))
        r,z=box[2],box[3];assert z[0]>0
        guard=[r,iadd(r,(fmpq(8),fmpq(8))),iadd(r,(fmpq(16),fmpq(16))),iadd(r,(fmpq(-2),fmpq(-2))),iadd(r,(fmpq(-8),fmpq(-8)))]
        assert all(a*b>0 for a,b in guard)
        ell=imul(r,iadd(r,(fmpq(-4),fmpq(-4))))
        elliptic=ell[0]>0;assert elliptic or ell[1]<0
        kval=ieval(K,box);assert kval[0]*kval[1]>0
        record={'center':list(map(str,center)),'radii':list(map(str,radii)),'inverse_approximation':[[str(x) for x in row] for row in C],
          'contraction_row_bounds':contraction,'self_map_row_bounds':images,'original_parameter_guard_nonzero':True,
          'K_interval':list(map(str,kval)),'K_nonzero':True,
          'elliptic':elliptic,'display_A_B_r_z':[mp.nstr(x,42) for x in sol],
          'display_h_g':[mp.nstr(1/mp.sqrt(sol[3]),42),mp.nstr(sol[2]/mp.sqrt(sol[3]),42)]}
        records.append(record)
        print('EXACT_CONTRACTION_BOX',index,'elliptic',elliptic,'h_g',record['display_h_g'],
              'max_self_map_bound',float(max(map(fmpq,images))),flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_rows':[0,1,6,12],'coordinate_order':['A','B','r','z'],
      'K_source_sha256':hashlib.sha256(ksource.read_bytes()).hexdigest(),
      'boxes':records,'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact rational contraction boxes prove unique real four-core roots. Each z>0 gives sign-related h,g pairs, using the previously certified forward source maps. Independent interval replay remains required.'}
    dest=HERE/'runs/real_gamma_interval.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<1900000
    print('COMPLETE','boxes',len(records),'seconds',round(out['seconds'],3),'rss',out['peak_rss_kb'],'bytes',dest.stat().st_size,flush=True)
if __name__=='__main__':main()
