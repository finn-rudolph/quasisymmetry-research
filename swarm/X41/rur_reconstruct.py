# Last updated 2026-11-22 20:47 by X41 (Codex)
"""Compare bounded rational reconstructions at two successive RUR precisions.
Stability is discovery evidence; exact Q source substitution remains required.
"""
import argparse,gzip,json,math,subprocess,time
from fractions import Fraction
from pathlib import Path
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent
def reconstruct(a,m):
    bound=math.isqrt(m//2);r0,r1,s0,s1=m,a%m,0,1
    while abs(r1)>bound:
        quotient=r0//r1;r0,r1,s0,s1=r1,r0-quotient*r1,s1,s0-quotient*s1
    if not s1 or abs(s1)>bound or math.gcd(r1,s1)!=1 or (a*s1-r1)%m:return None
    return Fraction(r1,s1)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521);ap.add_argument('--precision',type=int,default=64);a=ap.parse_args()
    start=time.monotonic();records=[]
    for k in (a.precision//2,a.precision):
        records.append(read_checkpoint(HERE/'runs'/f'rur_newton_p{a.prime}_k{k}.json.gz'))
    values=[]
    for d in records:values.append([d['P_coefficients']]+d['coordinates_X_Y_H'])
    result={};complete=True
    for i,name in enumerate(('P','X','Y','H')):
        nn=max(len(v[i]) for v in values);recons=[]
        for d,v in zip(records,values):
            modulus=a.prime**d['precision'];coeff=[int(c) for c in v[i]]+[0]*(nn-len(v[i]))
            recons.append([reconstruct(c,modulus) for c in coeff])
        stable={str(j):str(q) for j,(q,r) in enumerate(zip(*recons)) if q is not None and q==r}
        prefix=0
        for j in range(nn-1,-1,-1):
            if str(j) not in stable:break
            prefix+=1
        complete=complete and len(stable)==nn
        item={'coefficients':nn,'reconstructible_at_low':sum(q is not None for q in recons[0]),
              'reconstructible_at_high':sum(q is not None for q in recons[1]),'stable_count':len(stable),
              'stable_high_degree_prefix':prefix,'stable_coefficients':stable,
              'max_stable_numerator_bits':max((abs(Fraction(q).numerator).bit_length() for q in stable.values()),default=0),
              'max_stable_denominator_bits':max((Fraction(q).denominator.bit_length() for q in stable.values()),default=0)}
        result[name]=item;print(name,{k:v for k,v in item.items() if k!='stable_coefficients'},flush=True)
    output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'prime':a.prime,'precisions':[d['precision'] for d in records],'polynomials':result,
      'all_coefficients_stably_reconstructed':complete,'seconds':time.monotonic()-start,
      'scope':'Discovery only until all exact rational source equations are verified. Missing reconstructions do not exclude Q-definedness, a higher-height representation, or larger characteristic-zero degree.'}
    dest=HERE/'runs'/f'rur_reconstruct_p{a.prime}_k{a.precision}.json.gz';write_checkpoint(dest,output)
    print('COMPLETE_STABLE_RECONSTRUCTION',complete,'seconds',round(output['seconds'],3),flush=True)
if __name__=='__main__':main()
