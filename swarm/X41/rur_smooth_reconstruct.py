# Last updated 2026-11-22 22:38 by X41 (Codex)
"""Discovery with the common large denominator found by simultaneous LLL.

The first three LLL denominators are nested and have the same factor after
removing2,3,5,7. We test this *candidate*, not assume it is the true Q value.
All retained rationals still require exact Q source substitution.
"""
import argparse,hashlib,json,math,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent
SMALL=(2,3,5,7)

def nonsmooth(d):
    for p in SMALL:
        while d%p==0:d//=p
    return d

def candidate(a,m,base):
    r0,r1,s0,s1=m,(a*base)%m,0,1;best=None
    while r1:
        den=abs(s1)
        if den and nonsmooth(den)==1 and math.gcd(r1,s1)==1:
            bits=abs(r1).bit_length()+den.bit_length()
            if best is None or bits<best['combined_height_bits']:
                q=Fraction(r1,s1*base)
                assert (q.numerator-a*q.denominator)%m==0
                best={'value':str(q),'combined_height_bits':bits,
                      'small_denominator_bits':den.bit_length(),'scaled_numerator_bits':abs(r1).bit_length(),
                      'modulus_bit_margin':m.bit_length()-bits}
        quotient=r0//r1;r0,r1,s0,s1=r1,r0-quotient*r1,s1,s0-quotient*s1
    return best

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,required=True);ap.add_argument('--precision',type=int,required=True)
    ap.add_argument('--base-precision',type=int,default=512);ap.add_argument('--margin',type=int,default=128)
    a=ap.parse_args();start=time.monotonic()
    src=HERE/'runs'/f'rur_newton_p{a.prime}_k{a.precision}.json.gz'
    lattice=HERE/'runs'/f'rur_common_denominator_p{a.prime}_k{a.base_precision}.json.gz'
    data=read_checkpoint(src);ld=read_checkpoint(lattice)
    denominators=[int(v['candidates'][0]['denominator']) for v in ld['records']]
    assert all(denominators[i+1]%denominators[i]==0 for i in range(len(denominators)-1))
    bases=[nonsmooth(d) for d in denominators];assert len(set(bases))==1;base=bases[0]
    m=a.prime**a.precision;coeffs=list(map(int,data['P_coefficients']));records=[None]*len(coeffs)
    accepted=0;prefix=0;prefix_open=True;common=1
    print('BASE_CANDIDATE','bits',base.bit_length(),'precision',a.precision,flush=True)
    for j in range(len(coeffs)-1,-1,-1):
        rec=candidate(coeffs[j],m,base);records[j]=rec
        okay=rec is not None and rec['modulus_bit_margin']>=a.margin
        if okay:
            accepted+=1;common=math.lcm(common,Fraction(rec['value']).denominator)
            if prefix_open:prefix+=1
        else:prefix_open=False
        if j%50==0 or j==len(coeffs)-1:
            print('SMOOTH_PROGRESS','degree',j,'accepted',accepted,'top_prefix',prefix,'margin',None if rec is None else rec['modulus_bit_margin'],'seconds',round(time.monotonic()-start,2),flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'Auxiliary memory scope; preserve and escalate'
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'prime':a.prime,'precision':a.precision,'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (src,lattice)},
      'candidate_common_nonsmooth_denominator':str(base),'nonsmooth_denominator_bits':base.bit_length(),
      'smooth_primes':list(SMALL),'acceptance_margin_bits':a.margin,'accepted_count':accepted,
      'coefficient_count':len(coeffs),'top_degree_accepted_prefix':prefix,'accepted_common_denominator_bits':common.bit_length(),
      'coefficient_candidates':records,'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Structured rational discovery only. Nested LLL denominators and small-prime residual denominators suggest candidates; no Q identity, full degree, completeness, or negative reconstruction theorem is inferred.'}
    write_checkpoint(HERE/'runs'/f'rur_smooth_p{a.prime}_k{a.precision}.json.gz',out)
    print('COMPLETE','accepted',accepted,'prefix',prefix,'common_denominator_bits',common.bit_length(),'seconds',round(out['seconds'],2),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
