# Last updated 2026-11-22 22:14 by X41 (Codex)
"""Retain highest-precision RUR candidates even before lower-precision stability.

Discovery only. A complete candidate still requires exact Q source replay.
"""
import argparse,hashlib,math,resource,subprocess,time
from pathlib import Path
from flint import fmpz_mod_poly_ctx
from rur_newton import read_checkpoint,write_checkpoint
from rur_reconstruct import reconstruct
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,required=True);ap.add_argument('--precision',type=int,required=True)
    ap.add_argument('--raw-graphs',action='store_true');a=ap.parse_args();start=time.monotonic()
    src=HERE/'runs'/f'rur_newton_p{a.prime}_k{a.precision}.json.gz';d=read_checkpoint(src)
    modulus=a.prime**a.precision;ctx=fmpz_mod_poly_ctx(modulus);P=ctx(list(map(int,d['P_coefficients'])));den=P.derivative()
    values=[P]+[ctx(list(map(int,cs))) for cs in d['coordinates_X_Y_H']]
    if not a.raw_graphs:values=[P]+[den*f%P for f in values[1:]]
    names=['P','X','Y','H'] if a.raw_graphs else ['P','NX','NY','NH'];records={};complete=True
    for name,f in zip(names,values):
        candidates=[reconstruct(int(co),modulus) for co in f.coeffs()]
        common=1;count=0;height=0
        for co in candidates:
            if co is None:continue
            count+=1;common=math.lcm(common,co.denominator)
            height=max(height,abs(co.numerator).bit_length(),co.denominator.bit_length())
        record={'coefficient_count':len(candidates),'reconstructible_count':count,'all_reconstructible':count==len(candidates),
          'maximum_height_bits':height,'common_denominator_bits':common.bit_length(),
          'candidate_coefficients':[str(co) if co is not None else None for co in candidates]}
        records[name]=record;complete=complete and record['all_reconstructible']
        print('HIGH_CANDIDATE',name,{k:v for k,v in record.items() if k!='candidate_coefficients'},flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'prime':a.prime,'precision':a.precision,'source_checkpoint_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
      'source_sha256':d['source_sha256'],'derivative_denominator':not a.raw_graphs,'polynomials':records,
      'all_polynomials_reconstructible':complete,'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Unverified highest-precision rational candidates. Missing/unstable values give no negative conclusion; complete values need exact rational source identities and independent confirmation.'}
    tag='raw' if a.raw_graphs else 'derivative'
    write_checkpoint(HERE/'runs'/f'rur_high_{tag}_p{a.prime}_k{a.precision}.json.gz',out)
    print('COMPLETE','all_reconstructible',complete,'seconds',round(out['seconds'],3),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
