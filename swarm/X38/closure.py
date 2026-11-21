# Last updated 2026-11-21 10:10 by X38 (Codex)
"""Bounded-memory exact modular resultant closure; run through swarm/sw run X38.

Arrays C[i,j] are coefficients of eliminated x^i and retained y^j.
Geometric evaluation uses one convolution per x coefficient; interpolation uses
a product tree. No randomness enters the correctness or degree bound.
"""
import argparse
import hashlib
import json
import lzma
from pathlib import Path
import resource
import time
import numpy as np
from flint import nmod_poly, nmod_mpoly_ctx, fmpz, fq_default_ctx, fq_default_poly_ctx, fmpz_mod_poly_ctx

P0=2147483647
T0=time.time()
def log(*v): print('[%.3fs]'%(time.time()-T0),*v,flush=True)

def primitive(P):
    fac=[int(q) for q,e in fmpz(P-1).factor()]
    return next(q for q in range(2,P) if all(pow(q,(P-1)//r,P)!=1 for r in fac))

def geom_eval(C,P,start,q,count):
    """Evaluate retained variable at start*q**i, with a chirp convolution."""
    d=C.shape[1]-1
    chirp=[1]*(d+count)
    power=1
    for k in range(1,len(chirp)):
        chirp[k]=chirp[k-1]*power%P; power=power*q%P
    invq=pow(q,-1,P); invtri=[1]*(max(d,count)+1);power=1
    for k in range(1,len(invtri)):
        invtri[k]=invtri[k-1]*power%P;power=power*invq%P
    ap=[1]*(d+1)
    for k in range(1,d+1):ap[k]=ap[k-1]*start%P
    weights=np.array([ap[k]*invtri[k]%P for k in range(d+1)],dtype=np.int64)
    b=nmod_poly(chirp,P)
    out=np.zeros((count,C.shape[0]),dtype=np.int64)
    for row in range(C.shape[0]):
        aa=(C[row]*weights%P)[::-1].tolist()
        prod=nmod_poly(aa,P).mul_low(b,d+count)
        out[:,row]=[int(prod[d+i])*invtri[i]%P for i in range(count)]
    return out

def dense_eval(C,P,pts):
    pa=np.array(pts,dtype=np.int64);V=np.ones((len(pa),C.shape[1]),dtype=np.int64)
    for k in range(1,V.shape[1]):V[:,k]=V[:,k-1]*pa%P
    # Each dot accumulation < d*65535*(P-1); safely int64 for d<=65536.
    assert C.shape[1]<=65536
    Ct=C.T.copy()
    return (((V>>16)@Ct)%P*65536+((V&65535)@Ct))%P

def interpolate(xs,ys,P):
    tree=[[nmod_poly([-x%P,1],P) for x in xs]]
    while len(tree[-1])>1:
        lv=tree[-1]
        tree.append([lv[i]*lv[i+1] if i+1<len(lv) else lv[i] for i in range(0,len(lv),2)])
    rem=[tree[-1][0].derivative()]
    for lv in reversed(tree):rem=[rem[i//2]%node for i,node in enumerate(lv)]
    cur=[nmod_poly([y*pow(int(v[0]),-1,P)%P],P) for y,v in zip(ys,rem)]
    for lv in tree[:-1]:
        cur=[cur[i]*lv[i+1]+cur[i+1]*lv[i] if i+1<len(lv) else cur[i]
             for i in range(0,len(lv),2)]
    return cur[0]

def total_degree(C):
    nz=np.argwhere(C)
    assert len(nz)
    return int(nz.sum(axis=1).max())

def trim(C):
    nz=np.argwhere(C);assert len(nz)
    return C[:nz[:,0].max()+1,:nz[:,1].max()+1].copy()

def resultant(A,B,P,chunk=1024,method='geom',bound=None,cache=None):
    """Interpolate padded-degree Sylvester resultant, skipping degree-drop fibres.

    For total degrees d,e, degree_y Res_x <= d*e even when x-leading
    coefficients are nonconstant. Use d*e+1 good distinct points. Degree-drop
    specializations are skipped, never silently used with the wrong degree.
    """
    m,n=A.shape[0]-1,B.shape[0]-1
    assert m>0 and n>0, 'constant-in-eliminated-variable curves require a separate content check'
    if bound is None:
        bound=min(n*total_degree(A)+m*total_degree(B)-m*n,
                  n*(A.shape[1]-1)+m*(B.shape[1]-1))
    assert bound+100<P-1
    need=bound+1;q=primitive(P);xs=[];ys=[];start=1;offset=0
    cachekey=hashlib.sha256(A.tobytes()+B.tobytes()+str((P,A.shape,B.shape,bound,chunk,method)).encode()).hexdigest()
    if cache is not None:
        cache=Path(cache).resolve();assert cache.is_relative_to(Path('swarm/X38').resolve())
        cache.mkdir(parents=True,exist_ok=True)
    ev=res=0.
    while len(xs)<need+20:
        cnt=min(chunk,need+20-len(xs));pts=[];v=start
        for _ in range(cnt):pts.append(v);v=v*q%P
        cf=cache/('%09d.npz'%offset) if cache else None
        if cf and cf.exists():
            z=np.load(cf);assert str(z['key'])==cachekey and int(z['count'])==cnt and int(z['start'])==start
            xx=z['xs'].tolist();yy=z['ys'].tolist()
            assert str(z['digest'])==hashlib.sha256(z['xs'].tobytes()+z['ys'].tobytes()).hexdigest()
            xs.extend(xx);ys.extend(yy);offset+=cnt;start=v
            continue
        t=time.time()
        if method=='geom':EA=geom_eval(A,P,start,q,cnt);EB=geom_eval(B,P,start,q,cnt)
        else:EA=dense_eval(A,P,pts);EB=dense_eval(B,P,pts)
        ev+=time.time()-t;t=time.time()
        xx=[];yy=[]
        for i,x in enumerate(pts):
            if not EA[i,-1] or not EB[i,-1]:continue
            y=int(nmod_poly(EA[i].tolist(),P).resultant(nmod_poly(EB[i].tolist(),P)))
            xx.append(x);yy.append(y)
        xs.extend(xx);ys.extend(yy)
        if cf:
            xx=np.array(xx,dtype=np.uint32);yy=np.array(yy,dtype=np.uint32)
            temp=cf.with_suffix('.tmp')
            with temp.open('wb') as f:np.savez_compressed(f,key=cachekey,count=cnt,start=start,xs=xx,ys=yy,
                digest=hashlib.sha256(xx.tobytes()+yy.tobytes()).hexdigest())
            temp.replace(cf)
        res+=time.time()-t;offset+=cnt;start=v
        assert offset<P-1
        if offset//(16*chunk)!=(offset-cnt)//(16*chunk):log('samples',len(xs),'/',need+20,'eval_s',round(ev,2),'resultant_s',round(res,2))
    t=time.time();R=interpolate(xs[:need],ys[:need],P);it=time.time()-t
    assert all(int(R(x))==y for x,y in zip(xs[need:],ys[need:]))
    log('RESULTANT','degrees',total_degree(A),total_degree(B),'bound',bound,'actual',R.degree(),
        'eval_s',round(ev,3),'resultant_s',round(res,3),'interpolate_s',round(it,3),
        'peak_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return R

def load(path,P,transpose=False):
    if path.endswith('.xz'):
        c=json.loads(lzma.open(path,'rt').read());terms={(int(a),int(b)):int(v)%P for a,b,v in c['D']}
        C=np.zeros((max(a for a,b in terms)+1,max(b for a,b in terms)+1),dtype=np.int64)
        for (a,b),v in terms.items():C[a,b]=v
    else:
        z=np.load(path);assert int(z['P'])==P;C=z['D'].astype(np.int64)
    if transpose:C=C.T.copy()
    return trim(C)

def strip(C,P,vertical=()):
    # Remove x=0 and y=0 only when these whole lines have been excluded.
    nz=np.argwhere(C);vx,vy=map(int,nz.min(axis=0));C=C[vx:,vy:]
    factors=[('x',vx),('y',vy)]
    for root in vertical:
        n=0
        while C.shape[1]>1:
            ps=[nmod_poly(row.tolist(),P) for row in C]
            if any(int(f(root%P)) for f in ps):break
            ps=[f//nmod_poly([-root%P,1],P) for f in ps]
            C=np.array([[int(f[i]) for i in range(C.shape[1]-1)] for f in ps],dtype=np.int64);n+=1
        factors.append((root,n))
    log('STRIP',factors,'shape',C.shape,'total',total_degree(C))
    return trim(C)

def mpoly(C,P):
    ctx=nmod_mpoly_ctx.get(('x','y'),P)
    return ctx.from_dict({(int(i),int(j)):int(C[i,j]) for i,j in np.argwhere(C)})

def close(args):
    P=args.prime
    assert 2<P<2**31 and fmpz(P).is_prime()
    assert len(args.files)>=2
    manifests=[]
    for path in args.files:
        sha=hashlib.sha256(Path(path).read_bytes()).hexdigest();log('INPUT',path,'sha256',sha)
        if args.require_global:
            meta=json.loads((Path(path).parent/'global_identity.txt').read_text().split('\n',1)[1])
            assert meta['status']=='GLOBAL_POLYNOMIAL_IDENTITY_PASS' and meta['P']==P and meta['D_sha']==sha
            manifests.append(meta)
    if args.require_global:
        assert len({(m['core_sha'],m['plane']) for m in manifests})==1,'certificates come from different ideals or planes'
        assert manifests[0]['plane']=='h=3'
    cs=[strip(load(f,P,args.transpose),P,args.vertical) for f in args.files]
    assert all(c.shape[0]>1 for c in cs)
    t=time.time();G=mpoly(cs[0],P)
    for c in cs[1:]:G=G.gcd(mpoly(c,P))
    log('BIVARIATE_GCD','degree',G.total_degree(),'terms',len(G),'seconds',time.time()-t)
    if G.total_degree()>0:log('STOP shared curve remains');raise SystemExit(2)
    hashes=[hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in args.files]
    rs=[]
    for i,c in enumerate(cs[1:]):
        if args.pair is not None and args.pair!=i:continue
        pairg=mpoly(cs[0],P).gcd(mpoly(c,P))
        if pairg.total_degree()>0:
            assert len(cs)==3, 'shared pair curve: supply a third certificate'
            original=c;other=cs[2-i]
            for lam in range(1+i,9+i):
                shape=(max(original.shape[0],other.shape[0]),max(original.shape[1],other.shape[1]))
                c=np.zeros(shape,dtype=np.int64)
                c[:original.shape[0],:original.shape[1]]=original
                c[:other.shape[0],:other.shape[1]]=(c[:other.shape[0],:other.shape[1]]+lam*other)%P
                c=trim(c)
                if mpoly(cs[0],P).gcd(mpoly(c,P)).total_degree()==0:break
            else:
                log('OPEN no coprime anchored pair among eight verified mixtures');raise SystemExit(2)
            log('PAIR MIXTURE',i,'original plus',lam,'times other; coprime gcd checked')
        rf=Path(args.save+'_R%d.npz'%i) if args.save else None
        if args.merge:
            assert rf is not None
            z=np.load(rf);assert int(z['P'])==P and z['hashes'].tolist()==hashes
            assert z['vertical'].tolist()==args.vertical and bool(z['transpose'])==args.transpose
            r=nmod_poly(z['R'].tolist(),P)
        else:
            r=resultant(cs[0],c,P,args.chunk,args.method,
                cache=(args.save+'.pair%d'%i) if args.save else None)
            if rf:
                assert rf.resolve().is_relative_to(Path('swarm/X38').resolve())
                rf.parent.mkdir(parents=True,exist_ok=True)
                with rf.with_suffix('.tmp').open('wb') as f:np.savez_compressed(f,P=P,
                    R=np.array([int(v) for v in r.coeffs()],dtype=np.uint32),hashes=hashes,
                    vertical=args.vertical,transpose=args.transpose)
                rf.with_suffix('.tmp').replace(rf)
        rs.append(r)
    if args.pair is not None:
        assert len(rs)==1
        log('RESULTANT JOB COMPLETE pair',args.pair,'NOT a plane decision');return
    R=rs[0]
    for r in rs[1:]:R=R.gcd(r)
    original=R.degree()
    for root in [0]+args.vertical:
        fac=nmod_poly([-root%P,1],P)
        while R and not int(R(root%P)):R=R//fac
    log('PROJECTION','gcd_degree',original,'residual_degree',R.degree())
    ok=R.degree()==0
    if not ok and R and R.degree()<=args.fibre_limit:
        ok=fibres(cs,R,P,args.fibre_limit)
    log('CLOSURE','PASS no common zeros off excluded lines' if ok else 'OPEN shared curve or residual fibre needs original-jet closure')
    if args.save:
        out=Path(args.save).resolve();assert out.is_relative_to(Path('swarm/X38').resolve())
        np.savez_compressed(out,P=P,**{'R'+str(i):np.array([int(v) for v in r.coeffs()],dtype=np.uint32) for i,r in enumerate(rs)})
    if not ok:raise SystemExit(2)

def fibres(cs,R,P,limit):
    """Test every algebraic projection root, including extension-field roots."""
    _,factors=R.factor();ok=True
    for q,e in factors:
        assert q.degree()<=limit
        if q.degree()==1:
            root=-int(q[0])*pow(int(q[1]),-1,P)%P
            ps=[nmod_poly([int(nmod_poly(row.tolist(),P)(root)) for row in c],P) for c in cs]
        else:
            modulus=fmpz_mod_poly_ctx(P)([int(v) for v in q.coeffs()])
            field=fq_default_ctx(modulus=modulus,fq_type='FQ_NMOD')
            ring=fq_default_poly_ctx(field)
            ps=[ring([field([int(v) for v in (nmod_poly(row.tolist(),P)%q).coeffs()]) for row in c]) for c in cs]
        H=ps[0]
        for f in ps[1:]:H=H.gcd(f)
        # Only x=0 is excluded here. Do not discard other points sharing its projection.
        degree=H.degree();valuation=next((i for i in range(degree+1) if H[i]),-1)
        passed=degree>=0 and degree==valuation
        log('FIBRE','extension_degree',q.degree(),'multiplicity',e,'gcd_degree',degree,
            'x_valuation',valuation,'PASS' if passed else 'OPEN')
        ok=ok and passed
    return ok

def benchmark(args):
    P=args.prime;rng=np.random.default_rng(38);q=primitive(P)
    for d in args.degrees:
        A=rng.integers(1,P,size=(d+1,d+1),dtype=np.int64)
        for i in range(d+1):A[i,d-i+1:]=0
        B=A.copy();B[0,0]=(B[0,0]+1)%P
        # Independent B coefficients to avoid a special easy resultant family.
        B=rng.integers(1,P,size=A.shape,dtype=np.int64)
        for i in range(d+1):B[i,d-i+1:]=0
        pts=[pow(q,i,P) for i in range(args.chunk)]
        t=time.time();EG=geom_eval(A,P,1,q,args.chunk);tg=time.time()-t
        t=time.time();ED=dense_eval(A,P,pts);td=time.time()-t
        assert np.array_equal(EG,ED)
        t=time.time();EB=geom_eval(B,P,1,q,args.chunk);tb=time.time()-t
        t=time.time()
        vals=[int(nmod_poly(a.tolist(),P).resultant(nmod_poly(b.tolist(),P))) for a,b in zip(EG,EB)]
        tr=time.time()-t
        log('BENCH',json.dumps(dict(P=P,degree=d,chunk=args.chunk,geom_s=tg,dense_s=td,
             geom_pair_s=tg+tb,resultant_s=tr,per_pair_full_hours=((tg+tb+tr)*(d*d+1)/args.chunk/3600),
             peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)), 'checks',len(vals))
    for n in args.interpolation:
        xs=list(range(1,n+1));ys=[(x*x+17*x+38)%P for x in xs];t=time.time()
        R=interpolate(xs,ys,P);assert R==nmod_poly([38,17,1],P)
        log('INTERPOLATION',n,'seconds',time.time()-t,'peak_KiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)

def main():
    p=argparse.ArgumentParser();ss=p.add_subparsers(dest='cmd',required=True)
    a=ss.add_parser('close');a.add_argument('files',nargs='+');a.add_argument('--transpose',action='store_true')
    a.add_argument('--vertical',type=int,nargs='*',default=[]);a.add_argument('--method',choices=['geom','dense'],default='geom');a.add_argument('--save')
    a.add_argument('--fibre-limit',type=int,default=20000)
    a.add_argument('--require-global',action='store_true')
    a.add_argument('--pair',type=int,choices=[0,1]);a.add_argument('--merge',action='store_true')
    a=ss.add_parser('bench');a.add_argument('--degrees',type=int,nargs='*',default=[64,128,256,512,1024,1600]);a.add_argument('--interpolation',type=int,nargs='*',default=[10000,40000,160000])
    for a in ss.choices.values():a.add_argument('--prime',type=int,default=P0);a.add_argument('--chunk',type=int,default=256)
    a=p.parse_args();close(a) if a.cmd=='close' else benchmark(a)
if __name__=='__main__':main()
