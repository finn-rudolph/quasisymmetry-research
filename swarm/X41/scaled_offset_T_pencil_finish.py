# Last updated 2026-11-22 21:29 by X41 (Codex), moving-family assistant
"""Exact remaining factor, quotient-pencil, and degree checks; no large norm."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();names=['b','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);b,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    source_names=['scaled_offset_T_compact.json.gz','scaled_offset_T_compact_row0.json.gz','scaled_offset_T_compact_row4.json.gz',
      'scaled_offset_T_compact_row7.json.gz','scaled_offset_T_pencil_cert.json.gz']
    paths=[HERE/'runs'/name for name in source_names];model,row0,row4,row7,cert=[json.loads(gzip.decompress(p.read_bytes())) for p in paths]
    P=parse(model['P'],c,names);lam=parse(model['P_leading_coefficient'],c,names);q=2*r-3*z+6
    Qcurve=parse(cert['Qcurve'],c,names);Rcurve=parse(cert['Rcurve'],c,names)
    guard=z*r*(r+8)*(r+16)*(r-2)*(r-8)*q*lam;assert Qcurve.gcd(Rcurve).total_degree()==0
    assert Qcurve.gcd(guard).total_degree()==0 and Rcurve.gcd(guard).total_degree()==0
    norm_old=parse(cert['norm_old_U'],c,names);assert (norm_old/Qcurve).gcd(Qcurve).total_degree()==0
    def trunc(f):return c.from_dict({m:v for m,v in f.to_dict().items() if m[1]<2})
    def mul(a,d):return trunc(a*d)
    L=trunc(parse(row0['delta_coefficients'][1],c,names));Q=trunc(parse(row0['delta_coefficients'][2],c,names))
    rchecks=[]
    for row,source in [(4,row4),(7,row7)]:
        coeff=[trunc(parse(s,c,names)) for s in source['delta_coefficients']];S=coeff[-1];power=one
        for j in range(2,-1,-1):
            power=mul(power,Q);S=trunc(-mul(L,S)+mul(coeff[j],power))
        assert not S
        rchecks.append({'row':row,'raw_scalar_mod_r_squared':'0','resultant_r_divisibility':6})
    multiplier_checks=[]
    for row,expected in [(0,3),(4,5),(7,5)]:
        path=HERE/'runs'/f'scaled_offset_T_reduced_row{row}.json.gz';paths.append(path);d=json.loads(gzip.decompress(path.read_bytes()));powers=[]
        for rec in d['coefficients']:
            M=parse(rec['multiplier'],c,names);power=0
            while M!=one:
                M=M/lam;power+=1;assert power<20
            powers.append(power)
        assert max(powers)==expected;multiplier_checks.append({'row':row,'coefficient_powers':powers,'common_power':expected})
    cases=[]
    for fixed,value in [('r',6),('z',1)]:
        path=HERE/'runs'/f'scaled_offset_T_pencil_{fixed}{value}.json.gz';paths.append(path);data=json.loads(gzip.decompress(path.read_bytes()));i=names.index(fixed);j=3-i
        def evaluate(f):
            co={}
            for m,a in f.to_dict().items():assert m[0]==0;co[m[j]]=co.get(m[j],fmpq(0))+a*value**m[i]
            return fmpq_poly([co.get(k,0) for k in range(max(co,default=-1)+1)])
        quotients=[];records=[]
        for pencil,qp in zip(data['pencils'],[18,16]):
            # Evaluate the factor product without expanding it in two variables.
            factors=[(r,6),(q,qp),(lam,33),(Qcurve,6),(Rcurve,1)]
            factor=fmpq_poly([1]);degree=0
            for f,e in factors:factor*=evaluate(f)**e;degree+=e*int(f.degrees()[j])
            determinant=fmpq_poly(list(map(fmpq,pencil['coefficients_ascending'])));quotient,remainder=divmod(determinant,factor);assert not remainder
            upper=pencil['global_degree_upper_bound']-degree
            assert int(factor.degree())==degree and int(quotient.degree())==upper
            quotients.append(quotient)
            records.append({'row':pencil['target_row'],'factor_degree':degree,'global_quotient_degree_bound':upper,
              'quotient_degree':int(quotient.degree()),'bound_attained':True,'quotient_coefficients':list(map(str,quotient.coeffs()))})
        gcd=quotients[0].gcd(quotients[1]);assert gcd.degree()==0
        cases.append({'fixed':fixed,'value':value,'free_parameter':names[j],'quotient_pencils':records,'gcd':str(gcd)})
        print('COPRIME_QUOTIENT_PENCILS',fixed,value,[(rec['row'],rec['quotient_degree']) for rec in records],flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','names':names,'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
       'raw_scalar_r_checks':rchecks,'pseudo_multiplier_checks':multiplier_checks,
       'Macaulay_resultant_identity':'D_row = nonzero rational scalar * Lambda^33 * Res_b(P, Q^3 G_row(-L/Q)); exact formula before the integer row scalings used in the pencils.',
       'global_divisors':{'4':'r^6*q^18*Lambda^33*Qcurve^6*Rcurve','7':'r^6*q^16*Lambda^33*Qcurve^6*Rcurve'},
       'Qcurve':str(Qcurve),'Rcurve':str(Rcurve),'Lambda':str(lam),'cases':cases,
       'conclusion':'After the proved global divisions, the two parameter polynomials are coprime over Q[r,z]. See scaled_offset_T_pencil_proof.md for divisibility and degree-attainment arguments.',
       'scope':'Restricted T-kernel scalar chart only. All excluded parameter/coordinate loci remain explicitly separate; no full-incidence completeness assertion.'}
    print('OUTPUT',save_payload('scaled_offset_T_pencil_finish',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
