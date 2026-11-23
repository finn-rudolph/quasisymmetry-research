# Last updated 2026-11-22 21:54 by X41 (Codex), moving-family assistant
"""Retain different original matrix anchors on the A18 auxiliary branch."""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();path=HERE/'runs/scaled_offset_A18.json.gz';d=json.loads(gzip.decompress(path.read_bytes()));names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    ids=[rec['id'] for rec in d['restricted_rows']];rows=[[parse(s,c,names) for s in rec['coefficients']] for rec in d['restricted_rows']]
    triples=[('row_2','row_3','row_23'),('row_2','row_23','row_10'),('row_3','row_23','row_10'),('row_2','row_3','row_10')]
    minors=[];running=None
    for triple in triples:
        indices=[ids.index(s) for s in triple];a,b,v=[rows[i] for i in indices]
        det=a[0]*(b[1]*v[2]-b[2]*v[1])-a[1]*(b[0]*v[2]-b[2]*v[0])+a[2]*(b[0]*v[1]-b[1]*v[0]);assert det
        running=det if running is None else running.gcd(det);minors.append({'row_indices':indices,'row_ids':triple,'determinant':str(det)})
        print('EXTRA_MINOR',triple,'terms',len(det),'gcd_degree',running.degrees(),flush=True)
    d.update({'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()},'anchored_minors':minors,'gcd':str(running),
         'scope':'Four actual3x3 minors from four original matrix rows, using three anchor pairs. All vanish for any full rankdrop. Source substitution/guards inherited and retained.'})
    d.pop('gcd_chain',None);d.pop('gcd_factorization',None)
    print('OUTPUT',save_payload('scaled_offset_A18_extra',d),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
