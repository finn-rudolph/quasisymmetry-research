# Last updated 2026-11-22 21:44 by X41 (Codex), moving-family assistant
"""Actual two-row cross-product chart coverage on the T cubic; exact norms only."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();path=HERE/'runs/scaled_offset_T_alternative.json.gz';data=json.loads(gzip.decompress(path.read_bytes()));names=data['names']
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);b,r,z=c.gens();one=c.constant(1);P=parse(data['P'],c,names);q=2*r-3*z+6
    guards=[r,z,r+8,r+16,r-2,r-8,q];rows={row['id']:[parse(s,c,names) for s in row['coefficients']] for row in data['compact_matrix']}
    records=[];norms=[];gcd_chain=[];running=None
    for pair,components in [(('row_2','row_3'),[0,1,2]),(('row_2','row_23'),[0])]:
        a,d=[rows[k] for k in pair];cross=[a[1]*d[2]-a[2]*d[1],a[2]*d[0]-a[0]*d[2],a[0]*d[1]-a[1]*d[0]]
        common=cross[0]
        for f in cross[1:]:common=common.gcd(f)
        remainder=common;removed=one
        for factor in guards:
            while True:
                quotient,rem=divmod(remainder,factor)
                if rem:break
                remainder=quotient;removed*=factor
        assert remainder.total_degree()==0,'Nonparameter cross content must be retained as a separate case'
        primitive=[f/common for f in cross]
        rec={'pair':pair,'actual_cross':list(map(str,cross)),'cross_common':str(common),'common_parameter_part':str(removed),
             'common_rational_part':str(remainder),'primitive_direction':list(map(str,primitive)),'norms':[]}
        for index in components:
            N=P.resultant(primitive[index],'b');rest=N;unit=one
            for factor in guards:
                while True:
                    quotient,rem=divmod(rest,factor)
                    if rem:break
                    rest=quotient;unit*=factor
            rec['norms'].append({'component':index,'norm':str(N),'removed_parameter_unit':str(unit),'primitive_norm':str(rest)})
            norms.append(rest);running=rest if running is None else running.gcd(rest);gcd_chain.append(str(running))
            print('NORM',pair,index,'terms',len(N),'remaining_gcd_terms',len(running),'degrees',running.degrees(),flush=True)
        records.append(rec)
    assert running.total_degree()==0
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()},'names':names,'P':str(P),
         'records':records,'gcd_chain':gcd_chain,'final_gcd':str(running),
         'scope':'On original parameter/q chart with Lambda!=0, simultaneous failure of both actual cross-product charts has finite parameter projection. In two parameter variables, gcd1 means no common curve, not an empty/unit ideal.'}
    print('OUTPUT',save_payload('scaled_offset_T_chart_cover',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
