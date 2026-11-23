# Last updated 2026-11-22 23:25 by X41 (Codex), independent assistant
"""Native integer sign-extension and37-adic branch-identification replay."""
import json,math,subprocess,time,resource
from fractions import Fraction
from pathlib import Path
from rur_newton import read_checkpoint
import affine_gb as files
HERE=Path(__file__).resolve().parent
def horner(cs,t,p):
    value=0
    for c in reversed(cs):value=(value*t+c)%p
    return value
def main():
    start=time.monotonic();pp=HERE/'runs/rur_candidate_P.json.gz';ip=HERE/'runs/rur_P_irreducibility.json.gz';sp=HERE/'runs/rur_P_sign_extension.json.gz';bp=HERE/'runs/rur_prime37_identify.json.gz';priorp=HERE/'runs/check_rur_irreducibility.json';prior=json.loads(priorp.read_text());assert prior['passed'] and prior['sources'][files.ref(pp)]==files.sha(pp) and prior['sources'][files.ref(ip)]==files.sha(ip)
    P=read_checkpoint(pp);irreducible=read_checkpoint(ip);sign=read_checkpoint(sp);branch=read_checkpoint(bp);cs=list(map(int,P['primitive_integer_coefficients']));assert cs[0] and sign['source_sha256']==files.sha(ip)
    wit=sign['witness'];prime=wit['prime'];rec=next(r for r in irreducible['records'] if r['prime']==prime);fac=next(f for f in rec['factors'] if f['coefficients']==wit['factor_coefficients']);assert fac['degree']==wit['factor_degree']==626 and prime==101
    norm=(-1)**fac['degree']*fac['coefficients'][0]*pow(fac['coefficients'][-1],-1,prime)%prime;assert norm==wit['norm_of_t']==27 and pow(norm,(prime-1)//2,prime)==wit['legendre_power']==prime-1;assert cs[-1]%prime
    # Squarefreeness and factor irreducibility have the independent Singular gate above.
    p=37;t=19**2%p;derivative=[i*c for i,c in enumerate(cs)][1:];assert horner(cs,t,p)==branch['P_value']==0;der=horner(derivative,t,p);assert der==branch['P_derivative']==2;assert t==branch['t']==28
    paths=[pp,ip,sp,bp,priorp];coordinates=[];L=cs[-1]
    for k,(name,expected) in enumerate(zip(['NX','NY','NH'],[26,29,2])):
        path=HERE/'runs'/('rur_smooth_'+name+'_k1024.json.gz');paths.append(path);assert branch['source_hashes'][path.name]==files.sha(path);d=read_checkpoint(path);assert d['name']==name
        values=[Fraction(r['value']) for r in d['coefficient_candidates']];assert len(values)<=806;den=math.lcm(*(q.denominator for q in values));nums=[q.numerator*(den//q.denominator) for q in values];common=math.gcd(den,L);num=horner(nums,t,p)*(L//common)%p;dd=(den//common)*der%p;assert dd
        value=num*pow(dd,-1,p)%p;stored=branch['coordinates'][k];assert stored['name']==name and num==stored['numerator'] and dd==stored['denominator'] and value==stored['actual']==expected;coordinates.append(value)
    assert [coordinates[i]*19%37 for i in range(3)]==[13,33,1];assert branch['source_hashes'][pp.name]==files.sha(pp)
    # Deliberate numerator perturbation must fail the same source-coordinate gate.
    assert (num+1)*pow(dd,-1,p)%p!=expected
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();out={'updated':stamp+' by X41 (Codex)','passed':True,'P_of_g_squared_irreducible_degree':1612,'nonsquare_norm_witness':{'prime':101,'residue_degree':626,'norm_t':27,'Euler_power':100},'seed':{'prime':37,'t':28,'P_value':0,'P_derivative':2,'X_Y_H':coordinates,'g':19,'a2_a3_h':[13,33,1]},'seconds':time.monotonic()-start,'peak_RSS_KB':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'sources':{files.ref(p):files.sha(p) for p in paths},'fault_rejected':True,'scope':'Native replay of the nonsquare residue norm and exact rational-coordinate cancellation/reduction at37. Galois incidence and quadratic transport additionally use all four exact source identities and prior checked local charts/minors.'};(HERE/'runs/check_rur_sign_and_seed.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS_SIGN_EXTENSION_AND_SEED',round(out['seconds'],3),'RSS',out['peak_RSS_KB'],flush=True)
if __name__=='__main__':main()
