# Last updated 2026-11-22 20:42 by X41 (Codex), moving-family assistant
"""Authorized two-prime fixed-(r,z) all-maximal-minor calibration only.

Light scheduling scope100MB; a local interruption is not a math result.
"""
import argparse,gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from qslib import msolve
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--r',type=int,default=6);ap.add_argument('--z',type=int,default=1);args=ap.parse_args()
    start=time.time();source=HERE/'runs/scaled_offset_module_cubic.json.gz'
    d=json.loads(gzip.decompress(source.read_bytes()));c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    small=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.degrevlex)
    matrix=[];rvalue,zvalue=args.r,args.z
    for row in d['linear_consequences']:
        R=[]
        for s in row['coefficients']:
            terms={}
            for m,co in parse(s,c,d['names']).to_dict().items():
                key=m[:2];terms[key]=terms.get(key,0)+co*rvalue**m[2]*zvalue**m[3]
            R.append(small.from_dict(terms))
        matrix.append(R)
    polys=[];indices=[];zeros=[]
    for ids in itertools.combinations(range(len(matrix)),3):
        a,b,e=[matrix[i] for i in ids]
        det=a[0]*(b[1]*e[2]-b[2]*e[1])-a[1]*(b[0]*e[2]-b[2]*e[0])+a[2]*(b[0]*e[1]-b[1]*e[0])
        if det:polys.append(det);indices.append(ids)
        else:zeros.append(ids)
    assert len(indices)+len(zeros)==364
    print('INPUT all364 minors;nonzero',len(polys),'zero',len(zeros),'maxterms',max(map(len,polys)),flush=True)
    results=[]
    for p in [65521,65519]:
        stem=HERE/'runs'/f'scaled_offset_rank_r{rvalue}z{zvalue}_p{p}';inp=stem.with_suffix('.ms');answer=stem.with_suffix('.answer.txt')
        written=msolve.write_input(inp,polys,p,['A','B']);lint=msolve.lint_file(inp);assert lint.ok,lint.summary()
        print('SOLVING',p,'rows',written.n_polys,'input_bytes',inp.stat().st_size,'lint',lint.summary(),flush=True)
        run=msolve.run_msolve(inp,answer,timeout=840,mode='g2',threads=1,linalg=2,log_path=stem.with_suffix('.solver.txt'))
        result={'p':p,'input_sha256':written.sha256,'lint':lint.summary(),'answer_sha256':hashlib.sha256(answer.read_bytes()).hexdigest() if answer.exists() else None,
                'status':run.answer.status,'reason':run.answer.reason,'seconds':run.seconds,'rss_kb':run.max_rss_kb,
                'basis_elements':len(run.answer.basis),'vdim':run.answer.vdim() if run.answer.ok else None,
                'basis':run.answer.basis,'command':run.command,'soft100MB_crossed':run.max_rss_kb>100000}
        results.append(result);print('RESULT',p,result['status'],'basis_elements',result['basis_elements'],'vdim',result['vdim'],
                                    'seconds',round(run.seconds,3),'rss_kb',run.max_rss_kb,flush=True)
        if not run.answer.ok or run.max_rss_kb>100000:
            print('Scheduling escalation required; no inference from interruption/size.',flush=True);break
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'r':rvalue,'z':zvalue,'matrix_row_ids':[v['id'] for v in d['linear_consequences']],
         'nonzero_minor_row_triples':indices,'zero_minor_row_triples':zeros,'results':results,
         'scope':'CLAIM at this fixed parameter pair over the two listed finite fields only; no all-parameter/Q conclusion.',
         'soft_scope':'100MB; SW_TIMEOUT900; local interruption is scheduling evidence only.'}
    tag='scaled_offset_rank_probe' if (rvalue,zvalue)==(6,1) else f'scaled_offset_rank_probe_r{rvalue}z{zvalue}'
    (HERE/'runs'/(tag+'.json')).write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
