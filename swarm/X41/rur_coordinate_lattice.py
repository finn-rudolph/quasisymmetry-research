# Last updated 2026-11-22 22:43 by X41 (Codex)
"""LLL discovery of derivative-coordinate denominator factors, two primes.

Congruence matching is a discovery control, not a rational source certificate.
"""
import argparse,hashlib,math,resource,subprocess,time
from pathlib import Path
from flint import fmpz_mat,fmpz_mod_poly_ctx
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent
SMALL=(2,3,5,7)
def nonsmooth(d):
    for p in SMALL:
        while d%p==0:d//=p
    return d
def derivatives(p,k):
    path=HERE/'runs'/f'rur_newton_p{p}_k{k}.json.gz';d=read_checkpoint(path)
    m=p**k;c=fmpz_mod_poly_ctx(m);P=c(list(map(int,d['P_coefficients'])));D=P.derivative()
    values=[D*c(list(map(int,q)))%P for q in d['coordinates_X_Y_H']]
    return path,m,[list(map(int,f.coeffs()))+[0]*(806-len(f)) for f in values]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--precision',type=int,default=1024);a=ap.parse_args();start=time.monotonic()
    src,m,values=derivatives(65519,a.precision);other,mm,controls=derivatives(65521,128);records={}
    for name,cs,cc in zip(('NX','NY','NH'),values,controls):
        indices=list(range(805,-1,-1));trials=[]
        for count in (4,8,12):
            rows=[[0]*(count+1) for _ in range(count+1)];rows[0][0]=1
            for j,i in enumerate(indices[:count]):rows[0][j+1]=cs[i];rows[j+1][j+1]=m
            basis=fmpz_mat(rows).lll();items=[]
            for row in range(min(3,count+1)):
                vv=[int(basis[row,j]) for j in range(count+1)];den=vv[0]
                if not den or math.gcd(den,m)!=1:continue
                if den<0:vv=[-q for q in vv];den=-den
                assert all((den*cs[i]-q)%m==0 for i,q in zip(indices[:count],vv[1:]))
                matches=[(den*cc[i]-q)%mm==0 for i,q in zip(indices[:count],vv[1:])]
                item={'denominator':str(den),'denominator_bits':den.bit_length(),
                  'maximum_numerator_bits':max(abs(q).bit_length() for q in vv[1:]),
                  'fitted_independent_matches':sum(matches),'all_fitted_independent_match':all(matches),
                  'candidate_nonsmooth_denominator':str(nonsmooth(den)),
                  'nonsmooth_denominator_bits':nonsmooth(den).bit_length(),
                  'fitted_numerators':list(map(str,vv[1:]))}
                items.append(item)
                print('COORDINATE_LATTICE',name,count,row,{k:v for k,v in item.items() if k not in ('denominator','candidate_nonsmooth_denominator','fitted_numerators')},flush=True)
            trials.append({'fitted_coefficients':count,'candidates':items})
            assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'Auxiliary memory scope; preserve and escalate'
        good=[next((v for v in t['candidates'] if v['all_fitted_independent_match']),None) for t in trials]
        bases=[v['candidate_nonsmooth_denominator'] for v in good if v is not None]
        consistent=len(bases)==len(trials) and len(set(bases))==1
        records[name]={'trials':trials,'consistent_nonsmooth_base':consistent,
                       'candidate_nonsmooth_denominator':bases[0] if consistent else None}
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'precision':a.precision,'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (src,other)},
      'polynomials':records,'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact LLL congruences and independent-prime discovery controls for candidate denominators. No exact Q source identity or completeness inferred.'}
    write_checkpoint(HERE/'runs'/f'rur_coordinate_lattice_k{a.precision}.json.gz',out)
    print('COMPLETE','consistent_bases',{k:v['consistent_nonsmooth_base'] for k,v in records.items()},'seconds',round(out['seconds'],2),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
