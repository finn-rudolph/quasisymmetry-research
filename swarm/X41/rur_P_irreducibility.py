# Last updated 2026-11-22 23:04 by X41 (Codex)
"""Exact modular factor-degree certificates for the rational P candidate.

This proves a property of the explicit Q polynomial, independently of whether
the source-coordinate verification has completed.
"""
import hashlib,resource,subprocess,time
from pathlib import Path
from flint import fmpz_mod_poly_ctx
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent
def main():
    start=time.monotonic();src=HERE/'runs/rur_candidate_P.json.gz';data=read_checkpoint(src)
    cs=list(map(int,data['primitive_integer_coefficients']));n=len(cs)-1;possible=set(range(n+1));records=[]
    for p in (101,103,107,109,113,127,131,137):
        ctx=fmpz_mod_poly_ctx(p);P=ctx(cs)
        if P.degree()!=n or P.gcd(P.derivative()).degree()!=0:
            records.append({'prime':p,'good':False});continue
        unit,factors=P.factor();prod=ctx([int(unit)]);degrees=[];saved=[]
        for f,e in factors:
            assert f.is_irreducible();prod*=f**e
            degrees.extend([int(f.degree())]*e)
            saved.append({'coefficients':list(map(int,f.coeffs())),'multiplicity':e,'degree':int(f.degree()),'irreducible_checked':True})
        assert prod==P
        sums={0}
        for d in degrees:sums|={j+d for j in sums}
        possible&=sums
        records.append({'prime':p,'good':True,'unit':int(unit),'factors':saved,'degree_partition':sorted(degrees),
          'possible_Q_factor_degrees_after':sorted(possible)})
        print('FACTOR_DEGREES',p,sorted(degrees),'common_subset_degrees',sorted(possible),'seconds',round(time.monotonic()-start,2),flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'Auxiliary memory scope; preserve and escalate'
        if possible=={0,n}:break
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'degree':n,'records':records,
      'remaining_possible_Q_factor_degrees':sorted(possible),'irreducible_over_Q':possible=={0,n},
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Each good prime preserves the leading coefficient, and every Q factor degree must be a subset sum of its irreducible modular degrees. Intersection {0,n} proves Q irreducibility. Otherwise only the remaining necessary degrees are reported; no irreducibility conclusion.'}
    write_checkpoint(HERE/'runs/rur_P_irreducibility.json.gz',out)
    print('COMPLETE','irreducible_Q',out['irreducible_over_Q'],'seconds',round(out['seconds'],2),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
