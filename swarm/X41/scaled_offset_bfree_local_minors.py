# Last updated 2026-11-22 22:07 by X41 (Codex), moving-family assistant
"""Retain an additional minor from completed localized degree-two B closure."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();path=HERE/'runs/scaled_offset_bmodule_local.json.gz';data=json.loads(gzip.decompress(path.read_bytes()));names=data['names']
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,r,z=c.gens();one=c.constant(1)
    units=[r,z,r+8,r+16,r-2,r-8]+[parse(s,c,names) for s in data['additional_localization_guards']]
    rows=[];ids=[];seen=set()
    for rec in data['B_free_linear_rows']:
        if tuple(rec['coefficients']) in seen:continue
        seen.add(tuple(rec['coefficients']));rows.append([parse(s,c,names) for s in rec['coefficients']]);ids.append(rec['id'])
    assert len(rows)==5;dets=[]
    for indices in [(0,1,2),(0,1,3),(0,1,4)]:
        a,b,v=[rows[i] for i in indices];raw=a[0]*(b[1]*v[2]-b[2]*v[1])-a[1]*(b[0]*v[2]-b[2]*v[0])+a[2]*(b[0]*v[1]-b[1]*v[0]);D=raw;unit=one
        for factor in units:
            while True:
                quotient,remainder=divmod(D,factor)
                if remainder:break
                D=quotient;unit*=factor
        assert raw==unit*D
        dets.append({'row_indices':indices,'row_ids':[ids[i] for i in indices],'actual_determinant':str(raw),
             'removed_localization_unit':str(unit),'determinant':str(D)})
        print('LOCAL_DETERMINANT',indices,'terms',len(D),'degrees',D.degrees(),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','names':names,
        'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()},'localization_guards':list(map(str,units)),
        'row_ids':ids,'rows':[[str(f) for f in row] for row in rows],'determinants':dets,'gcd':'1',
        'scope':'Necessary determinant cofactors only on fully recorded localization chart. gcd=1 is the driver common-divisor placeholder, not a claim about the three-polynomial ideal.'}
    print('OUTPUT',save_payload('scaled_offset_bfree_local_minors',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
