# Last updated 2026-11-22 22:25 by X41 (Codex)
"""Small exact LLL discovery for a shared denominator of the RUR polynomial.

Held-out residue scores are discovery evidence, never a Q identity certificate.
"""
import argparse,hashlib,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpz_mat
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent
def centered(x,m):
    x%=m
    return x-m if x>m//2 else x
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,required=True);ap.add_argument('--precision',type=int,required=True)
    a=ap.parse_args();start=time.monotonic();src=HERE/'runs'/f'rur_newton_p{a.prime}_k{a.precision}.json.gz'
    d=read_checkpoint(src);M=a.prime**a.precision;cs=list(map(int,d['P_coefficients']));assert cs[-1]==1
    indices=list(range(len(cs)-2,-1,-1));records=[]
    for count in (4,8,12):
        rows=[[0]*(count+1) for _ in range(count+1)];rows[0][0]=1
        for j,i in enumerate(indices[:count]):rows[0][j+1]=cs[i];rows[j+1][j+1]=M
        basis=fmpz_mat(rows).lll();items=[]
        for row in range(min(4,count+1)):
            v=[int(basis[row,j]) for j in range(count+1)];D=v[0]
            assert all((D*cs[i]-q)%M==0 for i,q in zip(indices[:count],v[1:]))
            if not D or math.gcd(D,M)!=1:continue
            if D<0:D=-D;v=[-q for q in v]
            nums=[centered(D*cs[i],M) for i in indices[:min(96,len(indices))]]
            score=max(abs(q).bit_length() for q in nums[count:])
            item={'denominator':str(D),'denominator_bits':D.bit_length(),'fitted_numerator_max_bits':max(abs(q).bit_length() for q in v[1:]),
              'held_out_count':len(nums)-count,'held_out_max_numerator_bits':score,'modulus_bits':M.bit_length(),
              'held_out_bit_margin':M.bit_length()-score}
            if item['held_out_bit_margin']>=128:
                item['candidate_all_numerators']=[str(centered(D*co,M)) for co in cs[:-1]]+[str(D)]
            items.append(item)
            print('LLL_COMMON_DENOM',count,row,{k:v for k,v in item.items() if k not in ('denominator','candidate_all_numerators')},flush=True)
        records.append({'fitted_coefficients':count,'candidates':items})
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'prime':a.prime,'precision':a.precision,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'records':records,
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact lattice discovery and held-out modular residual heights only; no rational identity, degree classification, or negative Q-definedness result.'}
    write_checkpoint(HERE/'runs'/f'rur_common_denominator_p{a.prime}_k{a.precision}.json.gz',out)
    print('COMPLETE','seconds',round(out['seconds'],3),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
