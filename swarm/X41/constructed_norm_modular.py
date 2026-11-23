# Last updated 2026-11-22 23:11 by X41 (Codex), moving-family assistant
"""Monitored light modular solve of the exact norm-parameter source."""
import argparse,hashlib,json,os,signal,subprocess,threading,time
from pathlib import Path
from qslib import msolve
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,required=True);ap.add_argument('--guarded',action='store_true')
    ap.add_argument('--seconds',type=int,default=10600);ap.add_argument('--rss-kb',type=int,default=200000);a=ap.parse_args()
    assert a.prime in [65521,65519]
    tag=f'constructed_norm_{"guarded" if a.guarded else "plane"}_p{a.prime}'
    src=HERE/'cluster/inputs'/f'{tag}.ms';meta=json.loads(src.with_suffix('.meta.json').read_text())
    assert hashlib.sha256(src.read_bytes()).hexdigest()==meta['input_sha256'];lint=msolve.lint_file(src);assert lint.ok
    dest=HERE/'runs'/f'{tag}.basis.txt';log=HERE/'runs'/f'{tag}.solver.txt';stop=threading.Event();scope={'interrupted':False,'peak_total_rss_kb':0,'peak_child_rss_kb':0}
    def rss(pid):
        try:
            return next(int(s.split()[1]) for s in Path(f'/proc/{pid}/status').read_text().splitlines() if s.startswith('VmRSS:'))
        except (OSError,StopIteration):return 0
    def watch():
        while not stop.wait(.02):
            try:children=list(map(int,Path(f'/proc/{os.getpid()}/task/{os.getpid()}/children').read_text().split()))
            except OSError:children=[]
            childrss=sum(rss(pid) for pid in children);total=rss(os.getpid())+childrss
            scope['peak_total_rss_kb']=max(scope['peak_total_rss_kb'],total);scope['peak_child_rss_kb']=max(scope['peak_child_rss_kb'],childrss)
            if total>a.rss_kb:
                scope['interrupted']=True
                for pid in children:
                    try:os.kill(pid,signal.SIGTERM)
                    except ProcessLookupError:pass
                return
    worker=threading.Thread(target=watch,daemon=True);worker.start()
    try:run=msolve.run_msolve(src,dest,timeout=a.seconds,mode='g2',threads=1,max_pairs=64,linalg=2,log_path=log)
    finally:stop.set();worker.join()
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','input_sha256':meta['input_sha256'],'prime':a.prime,'guarded':a.guarded,
         'command':list(run.command),'returncode':run.returncode,'seconds':run.seconds,'max_child_rss_kb':run.max_rss_kb,
         'scope_monitor':scope,'solver_status':run.answer.status,'reason':run.answer.reason,
         'completed':run.answer.ok and not scope['interrupted'],'vdim':run.answer.vdim() if run.answer.ok and not scope['interrupted'] else None,
         'basis_size':len(run.answer.basis),'basis_sha256':hashlib.sha256(dest.read_bytes()).hexdigest() if dest.exists() else None,
         'evidence':'CLAIM modular solver output; independent source equality and Groebner replay still required. Resource interruption is not a mathematical result.'}
    (HERE/'runs'/f'{tag}.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
    if not out['completed']:raise SystemExit(2)

if __name__=='__main__':main()
