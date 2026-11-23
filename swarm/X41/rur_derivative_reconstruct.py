# Last updated 2026-11-22 20:58 by X41 (Codex)
"""Reconstruct derivative-denominator RUR numerators, avoiding graph heights."""
import argparse,subprocess,time
from pathlib import Path
from fractions import Fraction
from flint import fmpz_mod_poly_ctx
from rur_newton import read_checkpoint,write_checkpoint
from rur_reconstruct import reconstruct
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521);ap.add_argument('--precision',type=int,default=128);a=ap.parse_args()
    start=time.monotonic();records=[];allvalues=[]
    for k in (a.precision//2,a.precision):
        d=read_checkpoint(HERE/'runs'/f'rur_newton_p{a.prime}_k{k}.json.gz');records.append(d)
        modulus=a.prime**k;ctx=fmpz_mod_poly_ctx(modulus);P=ctx(list(map(int,d['P_coefficients'])));den=P.derivative()
        values=[list(map(int,P.coeffs()))]
        for cs in d['coordinates_X_Y_H']:
            n=den*ctx(list(map(int,cs)))%P;values.append(list(map(int,n.coeffs())))
        allvalues.append(values)
    result={};complete=True
    for i,name in enumerate(('P','NX','NY','NH')):
        count=max(len(v[i]) for v in allvalues);rr=[]
        for d,values in zip(records,allvalues):
            modulus=a.prime**d['precision'];co=values[i]+[0]*(count-len(values[i]))
            rr.append([reconstruct(c,modulus) for c in co])
        stable={str(j):str(q) for j,(q,r) in enumerate(zip(*rr)) if q is not None and q==r}
        prefix=0
        for j in range(count-1,-1,-1):
            if str(j) not in stable:break
            prefix+=1
        item={'coefficients':count,'stable_count':len(stable),'stable_high_degree_prefix':prefix,
          'stable_coefficients':stable,'reconstructible_low':sum(q is not None for q in rr[0]),
          'reconstructible_high':sum(q is not None for q in rr[1]),
          'max_stable_height_bits':max((max(abs(Fraction(q).numerator).bit_length(),Fraction(q).denominator.bit_length()) for q in stable.values()),default=0)}
        result[name]=item;complete=complete and len(stable)==count
        print(name,{k:v for k,v in item.items() if k!='stable_coefficients'},flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'prime':a.prime,'precisions':[d['precision'] for d in records],'polynomials':result,
      'all_coefficients_stably_reconstructed':complete,'denominator':'P derivative',
      'coordinate_interpretation':'X=NX/Pprime,Y=NY/Pprime,H=NH/Pprime in Q[t]/P; t=g^2,a2=X*g,a3=Y*g,h=H*g',
      'source_sha256':records[0]['source_sha256'],'seconds':time.monotonic()-start,
      'scope':'Discovery only. Complete stable rational data require exact Q source identities before acceptance; no height or Q-definedness conclusion from failure.'}
    write_checkpoint(HERE/'runs'/f'rur_derivative_reconstruct_p{a.prime}_k{a.precision}.json.gz',out)
    print('COMPLETE_STABLE_RECONSTRUCTION',complete,'seconds',round(out['seconds'],3),flush=True)
if __name__=='__main__':main()
