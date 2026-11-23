# Last updated 2026-11-22 23:42 by X41 (Codex)
"""Full original h=0 stage10, scaled and restricted to one nonzero offset.

The two charts U!=0 and V!=0 cover all noncandidate solutions. No normal
formula is imposed. All polynomial/source hashes and scaling exponents are
retained. A modular solve is discovery, never a characteristic-zero theorem.
"""
import argparse,gzip,hashlib,json,os,signal,subprocess,threading,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from qslib import msolve
H=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--chart',choices=['U','V'],default='U');ap.add_argument('--generate-only',action='store_true')
    ap.add_argument('--seconds',type=int,default=10500);ap.add_argument('--rss-kb',type=int,default=300000);a=ap.parse_args()
    assert a.prime==0 or a.prime>7
    src=H/'runs/hzero10_offsets.json.gz';d=json.loads(gzip.decompress(src.read_bytes()))
    oldnames=d['names'];old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    names=['inv','U','V','A','B','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex)
    inv,U,V,A,B,z=c.gens();polys=[];records=[]
    for row in d['rows']:
        f=parse(row['polynomial'],old,oldnames)
        weight=max(m[0]+2*m[1]+2*m[2]+3*m[3]+5*m[4] for m in f.to_dict())
        terms={}
        for m,co in f.to_dict().items():
            diff=weight-m[0]-2*m[1]-2*m[2]-3*m[3]-5*m[4]
            assert diff>=0 and diff%2==0
            mm=(0,m[1],m[2],m[3],m[4],diff//2)
            terms[mm]=terms.get(mm,0)+co
        ff=c.from_dict(terms);polys.append(ff)
        records.append({'index':row['index'],'labels':row['labels'],'weight':int(weight),'polynomial':str(ff)})
    polys.append(inv*z*({'U':U,'V':V}[a.chart])-1)
    tag=f'hzero10_extra_{a.chart}_p{a.prime}';inputpath=H/'runs'/f'{tag}.ms'
    written=msolve.write_input(inputpath,polys,a.prime,names);lint=msolve.lint_file(inputpath);assert lint.ok
    stamp=lambda:subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
    meta={'updated':stamp(),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
       'prime':a.prime,'chart':a.chart,'names':names,'input_sha256':written.sha256,'lint':lint.summary(),
       'coordinates':'z=g^-2,A=a2/g^3,B=a3/g^5,U=u/g^2,V=v/g^2; g!=0',
       'rows':records,'guard':f'z*{a.chart}!=0',
       'scope':'Equivalent ORIGINAL normalized stage10 on this nonzero-offset chart, with all reconstructed and free coordinates retained. Exact scaling, no candidate formula imposed.'}
    model=H/'runs'/f'{tag}.model.json.gz';packed=gzip.compress((json.dumps(meta,separators=(',',':'))+'\n').encode(),mtime=0)
    assert len(packed)<1900000 and inputpath.stat().st_size<1900000;model.write_bytes(packed)
    print('GENERATED',tag,'rows',len(polys),'bytes',inputpath.stat().st_size,flush=True)
    if a.generate_only:return
    dest=H/'runs'/f'{tag}.basis.txt';log=H/'runs'/f'{tag}.solver.txt';stop=threading.Event()
    scope={'interrupted':False,'peak_total_rss_kb':0,'peak_child_rss_kb':0}
    def rss(pid):
        try:return next(int(s.split()[1]) for s in Path(f'/proc/{pid}/status').read_text().splitlines() if s.startswith('VmRSS:'))
        except (OSError,StopIteration):return 0
    def watch():
        start=time.monotonic();last=0
        while not stop.wait(.05):
            try:children=list(map(int,Path(f'/proc/{os.getpid()}/task/{os.getpid()}/children').read_text().split()))
            except OSError:children=[]
            childrss=sum(rss(pid) for pid in children);total=rss(os.getpid())+childrss
            scope['peak_total_rss_kb']=max(scope['peak_total_rss_kb'],total);scope['peak_child_rss_kb']=max(scope['peak_child_rss_kb'],childrss)
            elapsed=time.monotonic()-start
            if elapsed-last>=20:print('MONITOR',round(elapsed,1),'RSS_KB',total,flush=True);last=elapsed
            if total>a.rss_kb:
                scope['interrupted']=True
                for pid in children:
                    try:os.kill(pid,signal.SIGTERM)
                    except ProcessLookupError:pass
                return
    worker=threading.Thread(target=watch,daemon=True);worker.start()
    try:run=msolve.run_msolve(inputpath,dest,timeout=a.seconds,mode='g2',threads=1,max_pairs=64,linalg=2,log_path=log)
    finally:stop.set();worker.join()
    out={'updated':stamp(),'input_sha256':written.sha256,'source_model':model.name,'prime':a.prime,'chart':a.chart,
       'command':list(run.command),'returncode':run.returncode,'seconds':run.seconds,'max_child_rss_kb':run.max_rss_kb,
       'scope_monitor':scope,'solver_status':run.answer.status,'reason':run.answer.reason,
       'completed':run.answer.ok and not scope['interrupted'],'vdim':run.answer.vdim() if run.answer.ok and not scope['interrupted'] else None,
       'basis_size':len(run.answer.basis),'basis_sha256':hashlib.sha256(dest.read_bytes()).hexdigest() if dest.exists() else None,
       'evidence':'CLAIM solver output. Resource interruption has no mathematical implication; larger continuation remains necessary.'}
    (H/'runs'/f'{tag}.json').write_text(json.dumps(out,indent=2)+'\n');print('FINAL',out,flush=True)
    if not out['completed']:raise SystemExit(75)

if __name__=='__main__':main()
