# Last updated 2026-11-22 23:52 by X41 (Codex)
"""Monitored strict-input solver; all answers remain solver CLAIMs."""
import argparse,hashlib,json,os,signal,subprocess,threading,time
from pathlib import Path
from qslib import msolve
H=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);ap.add_argument('--tag',required=True)
    ap.add_argument('--rss-kb',type=int,default=200000);ap.add_argument('--seconds',type=int,default=10500);a=ap.parse_args()
    src=Path(a.input).resolve();assert src.is_relative_to(H)
    lint=msolve.lint_file(src);assert lint.ok
    dest=H/'runs'/f'{a.tag}.basis.txt';log=H/'runs'/f'{a.tag}.solver.txt';stop=threading.Event()
    scope={'interrupted':False,'peak_total_rss_kb':0}
    def rss(pid):
        try:return next(int(s.split()[1]) for s in Path(f'/proc/{pid}/status').read_text().splitlines() if s.startswith('VmRSS:'))
        except (OSError,StopIteration):return 0
    def watch():
        start=time.monotonic();last=0
        while not stop.wait(.05):
            try:children=list(map(int,Path(f'/proc/{os.getpid()}/task/{os.getpid()}/children').read_text().split()))
            except OSError:children=[]
            total=rss(os.getpid())+sum(rss(pid) for pid in children);scope['peak_total_rss_kb']=max(scope['peak_total_rss_kb'],total)
            elapsed=time.monotonic()-start
            if elapsed-last>20:print('MONITOR',round(elapsed,1),'RSS_KB',total,flush=True);last=elapsed
            if total>a.rss_kb:
                scope['interrupted']=True
                for pid in children:
                    try:os.kill(pid,signal.SIGTERM)
                    except ProcessLookupError:pass
                return
    th=threading.Thread(target=watch,daemon=True);th.start()
    try:run=msolve.run_msolve(src,dest,timeout=a.seconds,mode='g2',threads=1,max_pairs=64,linalg=2,log_path=log)
    finally:stop.set();th.join()
    passed=run.answer.ok and not scope['interrupted']
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
       'source':str(src.relative_to(H)),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'command':list(run.command),
       'completed':passed,'solver_status':run.answer.status,'reason':run.answer.reason,'seconds':run.seconds,
       'returncode':run.returncode,'scope_monitor':scope,'vdim':run.answer.vdim() if passed else None,
       'basis_size':len(run.answer.basis),'evidence':'CLAIM; a resource interruption has no mathematical implication.'}
    (H/'runs'/f'{a.tag}.json').write_text(json.dumps(out,indent=2)+'\n');print('FINAL',out,flush=True)
    if not passed:raise SystemExit(75)

if __name__=='__main__':main()
