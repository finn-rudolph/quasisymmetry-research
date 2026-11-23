# Last updated 2026-11-22 22:49 by X41 (Codex)
"""Exact integer-polynomial verification of reconstructed rational coordinates.

Clear the derivative and constant denominators BEFORE substitution. Divide the
resulting integer polynomial by the primitive parameter polynomial. This avoids
huge rational intermediate remainders. Run only in the assigned heavy slot.
"""
import argparse,hashlib,math,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpz_poly
from qslib.msolve import parse_input
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent

def stamp():return subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
def digest(f):
    h=hashlib.sha256()
    for co in f:
        n=int(co);b=abs(n).to_bytes((abs(n).bit_length()+7)//8,'big')
        h.update(bytes([n<0]));h.update(len(b).to_bytes(8,'big'));h.update(b)
    return h.hexdigest()
def height(f):return max((abs(int(c)).bit_length() for c in f),default=0)
def integer_poly(qs):
    den=1
    for q in qs:den=math.lcm(den,q.denominator)
    return fmpz_poly([q.numerator*(den//q.denominator) for q in qs]),den

def homogenized_evaluation(source,D,images,powers=None,verbose=False):
    # source keys are(t exponent,X exponent,Y exponent,H exponent).
    n=max(sum(k[1:]) for k in source);x,y,h=images
    if powers is None:
        powers=[fmpz_poly([1])]
        for j in range(n):powers.append(powers[-1]*D)
    else:assert len(powers)>n
    px=[fmpz_poly([1])];py=[fmpz_poly([1])]
    for j in range(max(k[1] for k in source)):px.append(px[-1]*x)
    for j in range(max(k[2] for k in source)):py.append(py[-1]*y)
    groups={}
    for (tt,xx,yy,hh),co in source.items():groups.setdefault((xx,yy,hh),{})[tt]=co
    xy={k: px[k[0]]*py[k[1]] for k in set((xx,yy) for xx,yy,hh in groups)}
    out=fmpz_poly([])
    for j in range(n,-1,-1):
        if j<n:out*=h
        for (xx,yy,hh),cs in groups.items():
            if hh!=j:continue
            c=fmpz_poly([cs.get(i,0) for i in range(max(cs)+1)])
            out+=(xy[xx,yy]*c)*powers[n-j-xx-yy]
        if verbose:
            print('HORNER','H_exponent',j,'degree',out.degree(),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    return out

def selftest():
    P=fmpz_poly([-2,0,1]);D=P.derivative();X=fmpz_poly([4]);Y=fmpz_poly([0,4]);H=fmpz_poly([4,2])
    tests=[{(0,1,0,0):1,(1,0,0,0):-1},
           {(0,0,1,0):1,(0,0,0,0):-2},
           {(0,0,0,1):1,(0,1,0,0):-1,(0,0,0,0):-1},
           {(0,2,0,0):1,(0,0,0,0):-2}]
    for f in tests:
        val=homogenized_evaluation(f,D,[X,Y,H]);q,r=divmod(val,P)
        assert not r and P*q==val
    bad=homogenized_evaluation(tests[0],D,[X+1,Y,H]);q,r=divmod(bad,P);assert r
    print('SELFTEST_PASS','integer_homogenization','exact_division','fault_rejected',flush=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--indices',default='0,1,2,3');ap.add_argument('--self-test',action='store_true')
    a=ap.parse_args();selftest()
    if a.self_test:return
    start=time.monotonic();paths=[HERE/'runs/rur_candidate_P.json.gz']
    pd=read_checkpoint(paths[0]);assert pd['all_congruence_controls_pass'] and pd['squarefree_over_Q']
    P=fmpz_poly(list(map(int,pd['primitive_integer_coefficients'])));L=int(P.leading_coefficient())
    assert P.degree()==806 and P[0] and P.gcd(P.derivative()).degree()==0
    numerators=[];denominators=[]
    for name in ('NX','NY','NH'):
        path=HERE/'runs'/f'rur_smooth_{name}_k1024.json.gz';paths.append(path);data=read_checkpoint(path)
        assert data['accepted_count']==data['independent_prime_matches']==806
        values=[Fraction(v['value']) for v in data['coefficient_candidates']]
        num,den=integer_poly(values);g=math.gcd(L,den)
        numerators.append(num*(L//g));denominators.append(den//g)
    common=math.lcm(*denominators);D=P.derivative()*common
    images=[v*(common//d) for v,d in zip(numerators,denominators)]
    assert P.gcd(D).degree()==0
    src=HERE/'cluster/inputs/regular11_p0.ms';paths.append(src);raw=parse_input(src.read_text())
    assert raw.report.ok and raw.char==0 and raw.variables==('zinv','a2v','a3v','h0','g0')
    rows=[];parities=[];coefficient_scales=[]
    for f in raw.polys[:4]:
        parity=sum(next(iter(f)))%2;out={};scale=1
        for key,co in f.items():
            assert key[0]==0 and sum(key)%2==parity
            ee=(sum(key)//2,key[1],key[2],key[3]);assert ee not in out
            out[ee]=Fraction(co);scale=math.lcm(scale,out[ee].denominator)
        rows.append({k:int(v*scale) for k,v in out.items()});parities.append(parity);coefficient_scales.append(scale)
    indices=[int(i) for i in a.indices.split(',')];assert indices and all(i in range(4) for i in indices)
    degree=max(sum(k[1:]) for i in indices for k in rows[i]);powers=[fmpz_poly([1])]
    print('INPUTS','P_degree',P.degree(),'P_height',height(P),'D_height',height(D),'image_heights',list(map(height,images)),'max_homogeneous_degree',degree,flush=True)
    for j in range(degree):
        powers.append(powers[-1]*D)
        print('DENOMINATOR_POWER',j+1,'degree',powers[-1].degree(),'height',height(powers[-1]),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths};checks=[]
    for i in indices:
        began=time.monotonic();print('SOURCE_BEGIN',i,'terms',len(rows[i]),flush=True)
        value=homogenized_evaluation(rows[i],D,images,powers,True)
        print('SOURCE_EVALUATED',i,'degree',value.degree(),'height',height(value),'seconds',round(time.monotonic()-began,3),flush=True)
        quotient,remainder=divmod(value,P)
        assert not remainder,('NONZERO_Q_SOURCE_REMAINDER',i,remainder.degree())
        assert P*quotient==value,('INTEGER_QUOTIENT_REPLAY_FAILED',i)
        record={'updated':stamp(),'source_index':i,'source_hashes':hashes,'source_parity':parities[i],
          'source_integer_multiplier':str(coefficient_scales[i]),'parameter_polynomial_degree':806,
          'D_sha256':digest(D),'image_sha256':list(map(digest,images)),
          'cleared_value_degree':value.degree(),'cleared_value_height':height(value),'cleared_value_sha256':digest(value),
          'integer_quotient_degree':quotient.degree(),'integer_quotient_height':height(quotient),'integer_quotient_sha256':digest(quotient),
          'remainder_zero':True,'exact_integer_multiplication_replayed':True,
          'seconds':time.monotonic()-began,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          'scope':'Exact Q source identity after rational denominator clearing; P is squarefree and D is a unit in Q[t]/P. This constructs the stated component, not an upper bound or exhaustive classification.'}
        write_checkpoint(HERE/'runs'/f'rur_exact_source_row{i}.json.gz',record);checks.append(record)
        print('SOURCE_CERTIFIED',i,'seconds',round(record['seconds'],3),'rss_kb',record['peak_rss_kb'],flush=True)
        del value,quotient,remainder
    result={'updated':stamp(),'indices':indices,'source_hashes':hashes,'all_requested_source_identities_pass':True,
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact rational-source construction; complete four-row result requires indices0,1,2,3 certificates and independent review.'}
    write_checkpoint(HERE/'runs'/('rur_exact_source_'+''.join(map(str,indices))+'.json.gz'),result)
    print('CERTIFICATE_COMPLETE',result,flush=True)
if __name__=='__main__':main()
