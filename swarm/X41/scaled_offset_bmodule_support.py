# Last updated 2026-11-22 21:47 by X41 (Codex), moving-family assistant
"""Exact A-only determinant support from the first prolonged B-free module."""
import gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();path=HERE/'runs/scaled_offset_bmodule_prolong1.json.gz';d=json.loads(gzip.decompress(path.read_bytes()));names=d['names']
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,r,z=c.gens();rows=[];records=[];seen=set()
    for rec in d['B_free_linear_rows']:
        row=[parse(s,c,names) for s in rec['coefficients']];common=row[0]
        for f in row[1:]:common=common.gcd(f)
        primitive=[f/common for f in row];key=tuple(map(str,primitive))
        if key in seen:continue
        seen.add(key);rows.append(primitive);u,fac=common.factor()
        records.append({'source_row':rec['id'],'source_coefficients':list(map(str,row)),'common':str(common),
            'common_factorization':{'unit':str(u),'factors':[[str(f),int(e)] for f,e in fac]},'primitive_coefficients':list(map(str,primitive))})
    dets=[];running=None;gcds=[]
    for indices in itertools.combinations(range(len(rows)),3):
        a,b,v=[rows[i] for i in indices];D=a[0]*(b[1]*v[2]-b[2]*v[1])-a[1]*(b[0]*v[2]-b[2]*v[0])+a[2]*(b[0]*v[1]-b[1]*v[0])
        if not D:continue
        running=D if running is None else running.gcd(D);dets.append({'row_indices':indices,'determinant':str(D)});gcds.append(str(running))
        print('DETERMINANT',indices,'terms',len(D),'running_gcd_terms',len(running),'degrees',running.degrees(),'seconds',round(time.monotonic()-start,3),flush=True)
    unit,factors=running.factor();print('GCD_FACTORS',[(len(f),int(e),list(map(int,f.degrees())),str(f) if len(f)<25 else '') for f,e in factors],flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','names':names,
       'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()},'rows':records,'determinants':dets,'gcd_chain':gcds,
       'gcd':str(running),'gcd_factorization':{'unit':str(unit),'factors':[[str(f),int(e)] for f,e in factors]},
       'scope':'Primitive rows are necessary only where their fully recorded common contents are units. Gcd support over Q(r,z)[A] concerns generic parameters; resultant intersections/leading-coefficient loci remain to be analyzed.'}
    print('OUTPUT',save_payload('scaled_offset_bmodule_support',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
