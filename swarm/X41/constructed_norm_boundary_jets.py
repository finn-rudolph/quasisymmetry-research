# Last updated 2026-11-22 23:16 by X41 (Codex), moving-family assistant
"""Exact finite local-jet quotient lower bounds at the norm guard boundary.

No GB. Rational point(r,z)=(0,-1) and the pair(q(r),z)=(0,0),
q=r²-4r+2, are treated by finite algebra row spaces over Q.
"""
import argparse,gzip,hashlib,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_mat,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from constructed_norm_integer import load,save

HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--order',type=int,default=6);args=ap.parse_args();N=args.order;assert 2<=N<=12;start=time.monotonic()
    ctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);polys=[];hashes={}
    for lam in range(10):
        stem=HERE/'runs'/f'constructed_norm_integer_l{lam}';d=load(stem);polys.append(parse(d['primitive_quotient'],ctx,['r','z']))
        path=stem.with_name(stem.name+'.manifest.json');hashes[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
    # r^k = a_k(u)+r*b_k(u) modulo r²-4r+2-u, truncated modulo u^N.
    powers=[([1]+[0]*(N-1),[0]*N)]
    for k in range(128):
        aa,bb=powers[-1];an=[-2*bb[i]+(bb[i-1] if i else 0) for i in range(N)];bn=[aa[i]+4*bb[i] for i in range(N)];powers.append((an,bn))
    reports=[]
    for kind,rank in [('r0_zminus1',1),('quadratic_z0',2)]:
        basis=[(e,i,j) for i in range(N) for j in range(N-i) for e in range(rank)];pos={m:k for k,m in enumerate(basis)}
        images=[]
        for f in polys:
            co={}
            for (i,j),c in f.to_dict().items():
                i,j=int(i),int(j);assert int(c.q)==1;c=int(c.p)
                if kind=='r0_zminus1':
                    if i>=N:continue
                    for k in range(min(j,N-i-1)+1):
                        key=(0,i,k);co[key]=co.get(key,0)+c*math.comb(j,k)*(-1)**(j-k)
                else:
                    if j>=N:continue
                    for e in range(2):
                        for k in range(N-j):
                            val=c*powers[i][e][k]
                            if val:
                                key=(e,k,j);co[key]=co.get(key,0)+val
            co={m:c for m,c in co.items() if c};assert all(m in pos for m in co)
            assert all(not c for (e,i,j),c in co.items() if i+j==0),'Not a boundary zero'
            images.append(co)
        rows=[];labels=[]
        for s,co in enumerate(images):
            for e,i,j in basis:
                row=[0]*len(basis)
                for (f,k,l),c in co.items():
                    u,v=i+k,j+l
                    if u+v>=N:continue
                    if e+f<2:row[pos[(e+f,u,v)]]+=c
                    else:
                        row[pos[(1,u,v)]]+=4*c;row[pos[(0,u,v)]]-=2*c
                        if u+v+1<N:row[pos[(0,u+1,v)]]+=c
                if any(row):rows.append(row);labels.append([s,e,i,j])
        M=fmpq_mat(rows);red,mrank=M.rref();pivots=[next(j for j in range(red.ncols()) if red[i,j]) for i in range(mrank)]
        free=sorted(set(range(len(basis)))-set(pivots));kernels=[]
        for j in free:
            vec=[fmpq(0)]*len(basis);vec[j]=fmpq(1)
            for i,pivot in enumerate(pivots):vec[pivot]=-red[i,j]
            column=fmpq_mat([[x] for x in vec]);assert M*column==fmpq_mat(len(rows),1)
            kernels.append(list(map(str,vec)))
        report={'kind':kind,'order':N,'basis':[list(m) for m in basis],'source_images':[[[list(m),str(c)] for m,c in sorted(co.items())] for co in images],
                'row_labels':labels,'rows':len(rows),'columns':len(basis),'rank':mrank,'quotient_dimension':len(free),
                'independent_kernel_vectors':kernels,'kernel_free_columns':free,
                'relation':'u=r,z+1=v' if rank==1 else 'u=r²-4r+2,v=z; r²=4r-2+u',
                'truncation':'(u,v)^N=0; basis elements r^e*u^i*v^j with i+j<N'}
        reports.append(report)
        print('BOUNDARY_JET',kind,'order',N,'rows',len(rows),'columns',len(basis),'rank',mrank,'QUOTIENT_DIM',len(free),
              'seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS scope; checkpoint scheduling required')
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_hashes':hashes,'order':N,'reports':reports,'total_boundary_length_lower_bound':sum(x['quotient_dimension'] for x in reports),
         'scope':'Exact lengths of finite truncated quotient algebras; therefore LOWER bounds for total generic boundary length. Independent kernel witnesses verified; no claim of local length stabilization.'}
    stem=HERE/'runs'/f'constructed_norm_boundary_jets_N{N}';meta=save(stem,out)
    print('DONE boundary_lower_bound',out['total_boundary_length_lower_bound'],'compressed_bytes',meta['compressed_bytes'],'seconds',round(time.monotonic()-start,3),flush=True)

if __name__=='__main__':main()
