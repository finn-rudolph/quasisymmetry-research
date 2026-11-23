# Last updated 2026-11-22 22:23 by X41 (Codex), moving-family assistant
"""An exact complementary-profile determinant, checked as a full W74 unit."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import nmod_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();paths=[HERE/'runs'/s for s in ['scaled_offset_bmodule_profile74.json.gz','offT74_probe.json.gz','scaled_offset_bmodule_support.json.gz']]
    source,probe,support=[json.loads(gzip.decompress(path.read_bytes())) for path in paths];names=source['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,r,z=c.gens();one=c.constant(1)
    rows={rec['id']:[parse(s,c,names) for s in rec['coefficients']] for rec in source['B_free_linear_rows']}
    labels=['row_10','row_18','row_18_source_B1'];a,b,v=[rows[key] for key in labels]
    actual=a[0]*(b[1]*v[2]-b[2]*v[1])-a[1]*(b[0]*v[2]-b[2]*v[0])+a[2]*(b[0]*v[1]-b[1]*v[0]);D=actual;unit=one
    factors=[r,z,r+8,r+16,r-2,r-8]+[parse(s,c,names) for s in source['additional_localization_guards']]
    for factor in factors:
        while True:
            quotient,remainder=divmod(D,factor)
            if remainder:break
            D=quotient;unit*=factor
    assert actual==unit*D;print('PROFILE_DETERMINANT terms',len(D),'degrees',D.degrees(),flush=True)
    p=probe['prime'];rv=probe['rvalue'];W=nmod_poly(probe['W'],p);A0=nmod_poly(probe['A0'],p);zz=nmod_poly([0,1],p);zero=nmod_poly([],p);onep=nmod_poly([1],p)
    def scalar(co):assert int(co.q)%p;return int(co.p)%p*pow(int(co.q)%p,-1,p)%p
    def Apoly(f):
        out=[zero]*(int(f.degrees()[0])+1)
        for m,co in f.to_dict().items():out[m[0]]+=scalar(co)*pow(rv,m[1],p)*zz**m[2]
        return [v%W for v in out]
    pp=Apoly(D);value=zero
    for co in reversed(pp):value=(value*A0+co)%W
    g,s,t=value.xgcd(W);assert g==1;assert value*s+W*t==1
    G=parse(support['gcd'],c,names);old=[parse(rec['determinant'],c,names)/G for rec in support['determinants'][:2]]
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','names':names,
      'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},'selected_rows':labels,
      'selected_coefficients':[[str(f) for f in rows[key]] for key in labels],'actual_determinant':str(actual),
      'removed_localization_unit':str(unit),'cofactor':str(D),'old_cofactors':list(map(str,old)),
      'prime':p,'rvalue':rv,'W':probe['W'],'A0':probe['A0'],'value_on_W74':[int(x) for x in value.coeffs()],
      'value_inverse':[int(x) for x in s.coeffs()],'value_bezout_W':[int(x) for x in t.coeffs()],
      'scope':'Exact polynomial necessary on recorded localization chart. Its unit value over complete W74 is a modular diagnostic used to choose subsequent exact pencils.'}
    print('OUTPUT',save_payload('offT74_profile_minor',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
