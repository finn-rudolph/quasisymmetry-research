# Last updated 2026-11-22 22:44 by X41 (Codex)
"""Recover derivative-coordinate candidates using tested denominator factors.

Discovery with full independent-prime checks; Q source replay remains required.
"""
import hashlib,math,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from rur_newton import read_checkpoint,write_checkpoint
from rur_smooth_reconstruct import candidate
from rur_coordinate_lattice import derivatives
HERE=Path(__file__).resolve().parent
def main():
    start=time.monotonic();path=HERE/'runs/rur_coordinate_lattice_k1024.json.gz';lattice=read_checkpoint(path)
    src,m,values=derivatives(65519,1024);other,mm,controls=derivatives(65521,128);summary={}
    for name,cs,cc in zip(('NX','NY','NH'),values,controls):
        record=lattice['polynomials'][name];assert record['consistent_nonsmooth_base']
        base=int(record['candidate_nonsmooth_denominator']);records=[None]*806;accepted=matched=0;common=1
        print('BEGIN',name,'base_bits',base.bit_length(),flush=True)
        for j in range(805,-1,-1):
            rec=candidate(cs[j],m,base);records[j]=rec
            if rec is not None:
                q=Fraction(rec['value']);match=(q.numerator-cc[j]*q.denominator)%mm==0
                rec['independent_prime_match']=match;matched+=match
                if rec['modulus_bit_margin']>=128:
                    accepted+=1;common=math.lcm(common,q.denominator)
            if j%100==0 or j==805:
                print('PROGRESS',name,j,'accepted',accepted,'independent_matches',matched,'margin',None if rec is None else rec['modulus_bit_margin'],'seconds',round(time.monotonic()-start,2),flush=True)
            assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'Auxiliary memory scope; preserve and escalate'
        stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
        out={'updated':stamp+' by X41 (Codex)','name':name,'prime':65519,'precision':1024,
          'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (path,src,other)},
          'candidate_nonsmooth_denominator':str(base),'accepted_count':accepted,'independent_prime_matches':matched,
          'coefficient_count':806,'accepted_common_denominator_bits':common.bit_length(),
          'coefficient_candidates':records,'seconds':time.monotonic()-start,
          'scope':'Structured complete rational candidates if all coefficients pass; independent p65521^128 congruences are checked for every coefficient. Exact Q incidence identities and exhaustiveness remain separate.'}
        write_checkpoint(HERE/'runs'/f'rur_smooth_{name}_k1024.json.gz',out)
        summary[name]={'accepted_count':accepted,'independent_prime_matches':matched,'common_denominator_bits':common.bit_length()}
        print('POLYNOMIAL_COMPLETE',name,summary[name],flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'summary':summary,'all_candidates_pass':all(v['accepted_count']==v['independent_prime_matches']==806 for v in summary.values()),
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Rational candidate discovery only; exact Q source verification required.'}
    write_checkpoint(HERE/'runs/rur_smooth_coordinates_summary.json.gz',out)
    print('COMPLETE',out,flush=True)
if __name__=='__main__':main()
