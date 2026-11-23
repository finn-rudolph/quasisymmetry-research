# Last updated 2026-11-22 22:41 by X41 (Codex)
"""Check a complete candidate parameter polynomial at independent precisions.

These remain congruence checks, not an exact Q incidence certificate.
"""
import hashlib,json,math,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpz_poly
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent
def main():
    start=time.monotonic();src=HERE/'runs/rur_smooth_p65519_k512.json.gz';d=read_checkpoint(src)
    cs=[Fraction(v['value']) for v in d['coefficient_candidates']]
    assert len(cs)==807 and cs[-1]==1 and d['accepted_count']==807
    den=1
    for c in cs:den=math.lcm(den,c.denominator)
    nums=[c.numerator*(den//c.denominator) for c in cs]
    assert math.gcd(*nums)==1 and nums[-1]==den
    controls=[];sources=[src]
    for p,k in ((65519,1024),(65521,128)):
        q=HERE/'runs'/f'rur_newton_p{p}_k{k}.json.gz';sources.append(q)
        chk=read_checkpoint(q);m=p**k;expected=list(map(int,chk['P_coefficients']))
        mismatches=[j for j,(n,e) in enumerate(zip(nums,expected)) if (n-e*den)%m]
        assert len(expected)==len(nums)
        controls.append({'prime':p,'precision':k,'matching':not mismatches,'mismatch_count':len(mismatches),'first_mismatches':mismatches[:10]})
        print('CANDIDATE_CONTROL',controls[-1],flush=True)
    P=fmpz_poly(nums)
    squarefree=P.gcd(P.derivative()).degree()==0
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_hashes':{q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in sources},
      'degree':806,'primitive_integer_coefficients':list(map(str,nums)),
      'leading_coefficient_bits':den.bit_length(),'maximum_coefficient_bits':max(abs(v).bit_length() for v in nums),
      'controls':controls,'all_congruence_controls_pass':all(v['matching'] for v in controls),'squarefree_over_Q':squarefree,
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact primitive candidate and exact higher-precision/independent-prime congruences. These do not yet prove an exact Q source identity or completeness of the constructed/full parameter set.'}
    write_checkpoint(HERE/'runs/rur_candidate_P.json.gz',out)
    print('COMPLETE','all_congruences',out['all_congruence_controls_pass'],'squarefree',squarefree,
      'leading_bits',out['leading_coefficient_bits'],'max_bits',out['maximum_coefficient_bits'],'seconds',round(out['seconds'],2),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
