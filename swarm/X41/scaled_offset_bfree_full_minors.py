# Last updated 2026-11-22 22:14 by X41 (Codex), moving-family assistant
"""Small new determinant consequences from complete source B-prolongations."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();path=HERE/'runs/scaled_offset_bmodule_local3full.manifest.json';manifest=json.loads(path.read_text());parts=[]
    for part in manifest['parts']:
        raw=(HERE/'runs'/part['name']).read_bytes();assert hashlib.sha256(raw).hexdigest()==part['sha256'];parts.append(raw)
    raw=b''.join(parts);assert hashlib.sha256(raw).hexdigest()==manifest['assembled_sha256'];data=json.loads(gzip.decompress(raw))
    names=data['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,r,z=c.gens();one=c.constant(1)
    units=[r,z,r+8,r+16,r-2,r-8]+[parse(s,c,names) for s in data['additional_localization_guards']]
    rows={rec['id']:[parse(s,c,names) for s in rec['coefficients']] for rec in data['B_free_linear_rows']}
    a,b=[rows[key] for key in ['row_18_prolong_B0','row_27_prolong_B0']];dets=[];running=None
    for key in ['row_18_source_B1','row_10','row_27']:
        v=rows[key];actual=a[0]*(b[1]*v[2]-b[2]*v[1])-a[1]*(b[0]*v[2]-b[2]*v[0])+a[2]*(b[0]*v[1]-b[1]*v[0]);assert actual
        D=actual;unit=one
        for factor in units:
            while True:
                quotient,remainder=divmod(D,factor)
                if remainder:break
                D=quotient;unit*=factor
        running=D if running is None else running.gcd(D);dets.append({'row_ids':['row_18_prolong_B0','row_27_prolong_B0',key],
             'actual_determinant':str(actual),'removed_localization_unit':str(unit),'determinant':str(D)})
        print('FULL_DETERMINANT',key,'terms',len(D),'degrees',D.degrees(),'gcd_degree',running.degrees(),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','names':names,
        'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()},'assembled_source_sha256':manifest['assembled_sha256'],
        'localization_guards':list(map(str,units)),'selected_rows':{key:list(map(str,rows[key])) for key in ['row_18_prolong_B0','row_27_prolong_B0','row_18_source_B1','row_10','row_27']},
        'determinants':dets,'gcd':'1','actual_determinant_cofactor_gcd':str(running),
        'scope':'Necessary determinant cofactors on the fully recorded chart. gcd=1 is a driver common-factor placeholder; actual gcd is recorded separately.'}
    print('OUTPUT',save_payload('scaled_offset_bfree_full_minors',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
