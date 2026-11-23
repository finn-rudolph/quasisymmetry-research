# Last updated 2026-11-22 23:23 by X41 (Codex), independent assistant
"""Native integer replay of all22 boundary cokernel functionals.
Uses the closed binomial identity r=2+s,s²=2+u, independently of the
producer's recurrence and FLINT linear algebra. No matrix elimination.
"""
import argparse,json,math,subprocess,time,resource
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_constructed_norms import load
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--fault',action='store_true');args=ap.parse_args();start=time.monotonic();data,paths=load(HERE/'runs/constructed_norm_boundary_jets_N8');N=data['order'];assert N==8;polynomials=[];sources=list(paths)
    for lam in range(10):
        d,pp=load(HERE/'runs'/('constructed_norm_integer_l'+str(lam)));sources+=pp;assert data['source_hashes'][pp[0].name]==files.sha(pp[0]);f={}
        for co,m in parse_terms(d['primitive_quotient']):assert co.denominator==1;f[(m.get('r',0),m.get('z',0))]=int(co)
        polynomials.append(f)
    # For each exponent i, r^i=sum binomial(i,j)*2^(i-j)*(r-2)^j.
    # Even j=2k gives (2+u)^k; odd j=2k+1 gives (r-2)*(2+u)^k.
    rpower=[]
    for i in range(129):
        values=[[0]*N for e in range(2)]
        for j in range(i+1):
            k=j//2;factor=math.comb(i,j)*2**(i-j)
            for d in range(min(k,N-1)+1):
                c=factor*math.comb(k,d)*2**(k-d)
                if j%2:values[1][d]+=c;values[0][d]-=2*c
                else:values[0][d]+=c
        rpower.append(values)
    reports=[]
    for rec in data['reports']:
        kind=rec['kind'];rank=1 if kind=='r0_zminus1' else 2;assert kind in ['r0_zminus1','quadratic_z0'];basis=[(e,i,j) for i in range(N) for j in range(N-i) for e in range(rank)];assert basis==[tuple(m) for m in rec['basis']];pos={m:i for i,m in enumerate(basis)};images=[]
        for f,stored in zip(polynomials,rec['source_images']):
            out={}
            for (i,j),c in f.items():
                if rank==1:
                    if i>=N:continue
                    for k in range(min(j,N-i-1)+1):m=(0,i,k);out[m]=out.get(m,0)+c*math.comb(j,k)*(-1)**(j-k)
                else:
                    if j>=N:continue
                    for e in range(2):
                        for k in range(N-j):m=(e,k,j);out[m]=out.get(m,0)+c*rpower[i][e][k]
            out={m:c for m,c in out.items() if c};expected={tuple(m):int(c) for m,c in stored};assert out==expected;assert all(i+j>0 for e,i,j in out);images.append(out)
        kernels=[];free=rec['kernel_free_columns'];assert len(free)==len(set(free))==len(rec['independent_kernel_vectors'])==rec['quotient_dimension'];assert all(0<=i<len(basis) for i in free)
        for k,values in enumerate(rec['independent_kernel_vectors']):
            vv=[Fraction(c) for c in values];assert len(vv)==len(basis);assert [vv[j] for j in free]==[int(i==k) for i in range(len(free))];den=math.lcm(*(c.denominator for c in vv));kernels.append([int(c*den) for c in vv])
        labels=[];pairings=0
        for index,co in enumerate(images):
            for e,i,j in basis:
                row=[0]*len(basis)
                for (f,k,l),c in co.items():
                    a,b=i+k,j+l
                    if a+b>=N:continue
                    if e+f<2:row[pos[(e+f,a,b)]]+=c
                    else:
                        row[pos[(1,a,b)]]+=4*c;row[pos[(0,a,b)]]-=2*c
                        if a+b+1<N:row[pos[(0,a+1,b)]]+=c
                if not any(row):continue
                labels.append([index,e,i,j]);nonzero=[(k,c) for k,c in enumerate(row) if c]
                if args.fault and pairings==0:kernels[0][nonzero[0][0]]+=1
                for v in kernels:assert sum(c*v[k] for k,c in nonzero)==0,'INDEPENDENT_INTEGER_KERNEL_PAIRING_FAILED';pairings+=1
        assert labels==rec['row_labels'] and len(labels)==rec['rows'];reports.append({'kind':kind,'basis_dimension':len(basis),'all_generator_multiple_rows':len(labels),'independent_cokernel_functionals':len(kernels),'exact_integer_pairings':pairings});print('PASS_BOUNDARY',reports[-1],flush=True)
    assert sum(r['independent_cokernel_functionals'] for r in reports)==22==data['total_boundary_length_lower_bound']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();out={'updated':stamp+' by X41 (Codex)','passed':True,'reports':reports,'boundary_length_lower_bound':22,'seconds':time.monotonic()-start,'peak_RSS_KB':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'sources':{files.ref(p):files.sha(p) for p in sources},'scope':'Independent native integer source truncations/all ideal-generator multiples, with22 independent annihilating functionals. Proves boundary generic length lower bounds10+12, not local-length stabilization or reverse rank equality.'};(HERE/'runs/check_constructed_boundary_jets.json').write_text(json.dumps(out,indent=2)+'\n');print('COMPLETE22_BOUNDARY_LOWER_BOUND',round(out['seconds'],3),'RSS',out['peak_RSS_KB'],flush=True)
if __name__=='__main__':main()
