# Last updated 2026-11-22 21:49 by X41 (Codex), moving-family assistant
"""Substitute the A18 auxiliary background branch into all14 exact linear rows."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();paths=[HERE/'runs'/s for s in ['scaled_offset_bmodule_support.json.gz','scaled_offset_module_cubic.json.gz']]
    support,source=[json.loads(gzip.decompress(path.read_bytes())) for path in paths]
    cc=fmpq_mpoly_ctx.get(support['names'],ordering=Ordering.lex);cs=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex)
    names=['B','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);B,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    A18=next(parse(s,cc,support['names']) for s,e in support['gcd_factorization']['factors'] if len(parse(s,cc,support['names']))==18)
    AA=[c.from_dict({(0,m[1],m[2]):co for m,co in A18.to_dict().items() if m[0]==j}) for j in [0,1]];N,D=AA
    assert N.gcd(D).total_degree()==0
    rows=[];records=[]
    for rec in source['linear_consequences']:
        row=[parse(s,cs,source['names']) for s in rec['coefficients']];power=max(int(f.degrees()[0]) for f in row);out=[]
        for f in row:
            groups={}
            for m,co in f.to_dict().items():groups.setdefault(m[0],{})[(m[1],m[2],m[3])]=co
            out.append(sum((c.from_dict(raw)*(-N)**j*D**(power-j) for j,raw in groups.items()),zero))
        # Only original parameter units are removed; D is separately retained.
        common=next(f for f in out if f)
        for f in out:
            if f:common=common.gcd(f)
        unit=one
        for factor in [r,z,r+8,r+16,r-2,r-8,D]:
            while True:
                quotient,remainder=divmod(common,factor)
                if remainder:break
                common=quotient;unit*=factor
        out=[f/unit for f in out];rows.append(out);records.append({'id':rec['id'],'A18_leading_clearing_power':power,
             'removed_parameter_unit':str(unit),'coefficients':list(map(str,out))})
    ids=[rec['id'] for rec in records];i,j=[ids.index(s) for s in ['row_2','row_3']];a,b=rows[i],rows[j];minors=[];running=None;gcds=[]
    for k,v in enumerate(rows):
        if k in [i,j]:continue
        determinant=a[0]*(b[1]*v[2]-b[2]*v[1])-a[1]*(b[0]*v[2]-b[2]*v[0])+a[2]*(b[0]*v[1]-b[1]*v[0])
        if not determinant:continue
        running=determinant if running is None else running.gcd(determinant);minors.append({'row_indices':[i,j,k],'determinant':str(determinant)})
        gcds.append(str(running));print('A18_MINOR',ids[k],'terms',len(determinant),'gcd_degree',running.degrees(),'seconds',round(time.monotonic()-start,3),flush=True)
    unit,fac=running.factor();print('GCD_FACTORS',[(len(f),int(e),list(map(int,f.degrees()))) for f,e in fac],flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','names':names,
       'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},'A18_constant':str(N),'A18_leading':str(D),
       'gcd_A18_coefficients':str(N.gcd(D)),'restricted_rows':records,'anchored_minors':minors,'gcd_chain':gcds,
       'gcd':str(running),'gcd_factorization':{'unit':str(unit),'factors':[[str(f),int(e)] for f,e in fac]},
       'scope':'Exact substitution on A18-leading!=0. Its vanishing with A18 gives only finitely many parameter pairs since the two coefficients are coprime. Generic B support comes from the displayed gcd; special parameter loci are retained.'}
    print('OUTPUT',save_payload('scaled_offset_A18',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
