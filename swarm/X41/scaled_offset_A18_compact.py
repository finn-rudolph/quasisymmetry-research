# Last updated 2026-11-22 21:57 by X41 (Codex), moving-family assistant
"""Exact gamma=D²B compactification and global Lambda² resultant factors."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();names=['B','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);B,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    paths=[HERE/'runs'/s for s in ['scaled_offset_A18.json.gz','scaled_offset_A18_extra.json.gz','scaled_offset_T_compact.json.gz']]
    old,extra,model=[json.loads(gzip.decompress(path.read_bytes())) for path in paths]
    D=parse(old['A18_leading'],c,names);N=parse(old['A18_constant'],c,names);lam=parse(model['P_leading_coefficient'],c,names)
    q=2*r-3*z+6;Ct=parse(model['C'],c,names);link=-16*q*N+Ct*D;linkscalar,rem=divmod(link,lam);assert not rem and linkscalar.total_degree()==0
    allrecords=[];leading=None;F=None
    for label,data in [('A18',old),('A18extra',extra)]:
        G=parse(data['gcd'],c,names);records=[]
        for index,rec in enumerate(data['anchored_minors'][:3]):
            source=parse(rec['determinant'],c,names)/G;compact=zero
            for j in range(int(source.degrees()[0])+1):
                co=c.from_dict({(0,m[1],m[2]):v for m,v in source.to_dict().items() if m[0]==j});part,remainder=divmod(co,D**(2*j));assert not remainder
                compact+=part*B**j
            check=c.from_dict({(0,0,0):0})
            for m,co in compact.to_dict().items():check+=co*B**m[0]*D**(2*m[0])*r**m[1]*z**m[2]
            assert check==source
            if index==0:
                if F is None:F=compact;leading=c.from_dict({(0,m[1],m[2]):v for m,v in F.to_dict().items() if m[0]==2})
                else:assert F==compact
            rest=compact;mult=one;quotient=zero;steps=0
            while rest and int(rest.degrees()[0])>=2:
                degree=int(rest.degrees()[0]);top=c.from_dict({(0,m[1],m[2]):v for m,v in rest.to_dict().items() if m[0]==degree})
                quotient=leading*quotient+top*B**(degree-2);rest=leading*rest-top*B**(degree-2)*F;mult*=leading;steps+=1
            assert mult*compact==quotient*F+rest
            if index:
                remainder_over_lambda,rem=divmod(rest,lam);assert not rem
            else:remainder_over_lambda=zero
            records.append({'index':index,'source_cofactor':str(source),'compact':str(compact),'degree':int(compact.degrees()[0]),
                 'pseudo_leading_power':steps,'P_quotient':str(quotient),'remainder_over_Lambda':str(remainder_over_lambda),
                 'identity':'leading^power*compact = P_quotient*F + Lambda*remainder_over_Lambda'})
            print('COMPACT',label,index,'terms',len(compact),'pseudo_remainder_terms',len(rest),flush=True)
        allrecords.append({'model':label,'records':records})
    assert leading.gcd(lam).total_degree()==0 and D.gcd(lam).total_degree()==0
    cases=[]
    for fixed,value in [('r',6),('z',1)]:
        i=names.index(fixed);j=3-i
        def evaluate(f):
            co={}
            for m,v in f.to_dict().items():assert m[0]==0;co[m[j]]=co.get(m[j],fmpq(0))+v*value**m[i]
            return fmpq_poly([co.get(k,0) for k in range(max(co,default=-1)+1)])
        results=[];gcd=None;attained=False
        for label in ['A18','A18extra']:
            path=HERE/'runs'/f'scaled_offset_resultant_{label}_{fixed}{value}.json.gz';paths.append(path);data=json.loads(gzip.decompress(path.read_bytes()))
            for rec in data['pencils']:
                m,n=rec['source_degrees'];dp=2*m*n;factor=evaluate(D)**dp*evaluate(lam)**2
                det=fmpq_poly(list(map(fmpq,rec['coefficients_ascending'])));quotient,remainder=divmod(det,factor);assert not remainder
                upper=rec['global_degree_upper_bound']-dp*int(D.degrees()[j])-2*int(lam.degrees()[j]);hit=quotient.degree()==upper
                attained|=hit;gcd=quotient if gcd is None else gcd.gcd(quotient)
                results.append({'model':label,'pair':rec['pair'],'D_power':dp,'Lambda_power':2,'global_quotient_degree_bound':upper,
                    'quotient_degree':int(quotient.degree()),'bound_attained':hit,'quotient_coefficients':list(map(str,quotient.coeffs()))})
        assert attained and gcd.degree()==0
        cases.append({'fixed':fixed,'value':value,'quotient_pencils':results,'gcd':str(gcd),'at_least_one_bound_attained':attained})
        print('ALL_QUOTIENT_GCD',fixed,value,str(gcd),'degrees',[rec['quotient_degree'] for rec in results],flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','names':names,
        'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},'D':str(D),'N':str(N),
        'Lambda':str(lam),'T_on_A18_numerator_Lambda_scalar':str(linkscalar),'F':str(F),'F_leading':str(leading),
        'gcd_Fleading_Lambda':str(leading.gcd(lam)),'gcd_D_Lambda':str(D.gcd(lam)),'records':allrecords,'pencil_quotients':cases,
        'scope':'Global D^(2mn) factor follows from gamma=D²B. Global Lambda² follows from the displayed pseudoremainders and leading coefficient coprimeLambda. Quotient-pair gcd1 and one attained degree bound per parameter exclude all common parameter curves. A18 offT has Lambda unit via exact T-link.'}
    print('OUTPUT',save_payload('scaled_offset_A18_compact',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
