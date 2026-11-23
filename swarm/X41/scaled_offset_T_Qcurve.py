# Last updated 2026-11-22 21:35 by X41 (Codex), moving-family assistant
"""Exact linear beta subresultant on the old-direction Qc boundary; no GB."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();names=['b','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);b,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    paths=[HERE/'runs'/s for s in ['scaled_offset_T_compact.json.gz','scaled_offset_T_pencil_cert.json.gz','scaled_offset_T_alternative.json.gz']]
    model,cert,alt=[json.loads(gzip.decompress(p.read_bytes())) for p in paths]
    P=parse(model['P'],c,names);U=parse(model['direction'][0],c,names);Qc=parse(cert['Qcurve'],c,names)
    q=2*r-3*z+6;removed=one
    for factor in [r,z,r+8,r+16,r-2,r-8,q]:
        while True:
            quotient,remainder=divmod(U,factor)
            if remainder:break
            U=quotient;removed*=factor
    def coefficients(f):
        return [c.from_dict({(0,m[1],m[2]):co for m,co in f.to_dict().items() if m[0]==j}) for j in range(int(f.degrees()[0])+1)]
    pp=coefficients(P);vv=coefficients(U);assert len(pp)==4 and len(vv)==3
    W=vv[2]*P-pp[3]*b*U;ww=coefficients(W);linear=vv[2]*W-ww[2]*U;dd=coefficients(linear);assert len(dd)==2
    common=dd[0].gcd(dd[1]);linear=linear/common;D,C=coefficients(linear)
    assert common*(C*b+D)==vv[2]**2*P-(pp[3]*vv[2]*b+ww[2])*U
    assert C.gcd(Qc).total_degree()==0 and vv[2].gcd(Qc).total_degree()==0
    print('LINEAR_GRAPH terms',len(C),len(D),'degrees',C.degrees(),D.degrees(),flush=True)
    substitutions=[]
    for label,coeffs in [('P',pp),('oldU',vv)]:
        degree=len(coeffs)-1;num=sum((co*(-D)**j*C**(degree-j) for j,co in enumerate(coeffs)),zero)
        quotient,remainder=divmod(num,Qc);assert not remainder
        substitutions.append({'label':label,'clearing_C_power':degree,'Qc_quotient':str(quotient)})
        print('GRAPH_SUBSTITUTION',label,'Qc_quotient_terms',len(quotient),'seconds',round(time.monotonic()-start,3),flush=True)
    # A full-degree irreducible slice plus primitive z-content certifies Qc irreducible.
    groups={}
    for m,co in Qc.to_dict().items():groups.setdefault(m[2],{})[(0,m[1],0)]=co
    content=None
    for raw in groups.values():
        f=c.from_dict(raw);content=f if content is None else content.gcd(f)
    assert content.total_degree()==0
    raw={}
    for m,co in Qc.to_dict().items():raw[m[2]]=raw.get(m[2],fmpq(0))+co*6**m[1]
    slice_poly=fmpq_poly([raw.get(i,0) for i in range(max(raw)+1)]);unit,fac=slice_poly.factor()
    assert int(slice_poly.degree())==int(Qc.degrees()[2]) and len(fac)==1 and fac[0][1]==1
    assert int(fac[0][0].degree())==int(Qc.degrees()[2])
    cross=parse(alt['cross_common'],c,names);cross_degree=int(cross.degrees()[0])
    cross_norm=P.resultant(cross,'b');cross_gcd=cross_norm.gcd(Qc)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'names':names,'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
      'P':str(P),'oldU_primitive':str(U),'oldU_removed_parameter_unit':str(removed),'Qc':str(Qc),
      'C':str(C),'D':str(D),'linear_common':str(common),'oldU_leading':str(vv[2]),'P_leading':str(pp[3]),
      'linear_identity_P_coefficient':str(vv[2]**2),'linear_identity_U_coefficient':str(-(pp[3]*vv[2]*b+ww[2])),
      'graph_substitutions':substitutions,'gcd_C_Qc':str(C.gcd(Qc)),'gcd_Uleading_Qc':str(vv[2].gcd(Qc)),
      'Qc_z_content':str(content),'Qc_r6_slice':list(map(str,slice_poly.coeffs())),
      'Qc_r6_irreducible_factor':list(map(str,fac[0][0].coeffs())),
      'alternative_cross_common':str(cross),'alternative_cross_common_degree_beta':cross_degree,
      'alternative_cross_common_norm':str(cross_norm),'gcd_Qc_alternative_cross_common_norm':str(cross_gcd),
      'scope':'Generic Qc graph; C or oldU-leading zeros remain finite parameter exceptions. The exact graph identities do not assert original scalar equations vanish.'}
    print('ALT_CROSS_COMMON_NORM_GCD',str(cross_gcd),flush=True)
    print('OUTPUT',save_payload('scaled_offset_T_Qcurve',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
