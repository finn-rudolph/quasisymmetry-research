# Last updated 2026-11-22 17:25 by X41 (Codex)
"""Long generic-fibre GB, with explicit resource status and retained artifacts.
Run only through swarm/sw run X41. Rational-function coefficients keep h,g symbolic.
"""
import argparse,gzip,hashlib,json,os,signal,subprocess,time
from pathlib import Path
from singular_log_audit import fatal_messages
HERE=Path(__file__).resolve().parent

def retain(path):
    if not path.exists():return []
    if path.stat().st_size<=1900000:return [path.name]
    gz=Path(str(path)+'.gz')
    with path.open('rb') as src,gzip.open(gz,'wb') as dst:
        while chunk:=src.read(1024*1024):dst.write(chunk)
    sha=hashlib.sha256()
    with path.open('rb') as src:
        while chunk:=src.read(1024*1024):sha.update(chunk)
    print('PACKED',path.name,'original_bytes',path.stat().st_size,'sha256',sha.hexdigest(),flush=True)
    path.unlink()
    if gz.stat().st_size<=1900000:return [gz.name]
    parts=[]
    with gz.open('rb') as src:
        i=0
        while chunk:=src.read(1800000):
            p=Path(str(gz)+f'.part{i:03d}');p.write_bytes(chunk);parts.append(p.name);i+=1
    gz.unlink();return parts

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,default=10)
    ap.add_argument('--prime',type=int,default=0);ap.add_argument('--order',default='dp')
    ap.add_argument('--seconds',type=int,default=10500);ap.add_argument('--tag',default='generic10Q')
    ap.add_argument('--lex',action='store_true');ap.add_argument('--generate-only',action='store_true')
    a=ap.parse_args();assert a.stage in (9,10,11);assert 1<=a.seconds<=172800
    assert a.tag.replace('_','').isalnum();assert a.order=='dp' or a.order.startswith('wp(')
    source=HERE/'runs'/'reduced_L11.json.gz';d=json.loads(gzip.decompress(source.read_bytes()))
    av=d['par'][2:a.stage-3];names=['vs1','vr2','vr3']+av
    polys=[]
    for row in d['residual']:
        if row['st']>a.stage:continue
        polys.append(' + '.join('('+f+')'+('' if n=='s0' else '*'+{'s1v':'vs1','nr2':'vr2','nr3':'vr3'}[n]) for n,f in row['r'].items()))
    base=HERE/'runs'/a.tag
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    body=[f'// Last updated {stamp} by X41 (Codex)','short=0; option(redSB);',
          f'ring R=({a.prime},h0,g0),('+','.join(names)+'),'+a.order+';',
          'ideal I='+',\n'.join(polys)+';',
          'print("INPUT_ROWS "+string(size(I)));',
          'I=interred(I); print("INTERRED_ROWS "+string(size(I)));',
          'ideal G=std(I);',
          'print("GENERIC_DIM "+string(dim(G))+" SIZE "+string(size(G))+" MULT "+string(mult(G)));',
          f'write("{base}.basis.txt",G);',
          'ideal rem=reduce(I,G); print("INPUT_REMAINDER_SIZE "+string(size(rem)));']
    if a.lex:
        body+=['if(dim(G)==0){',
               f'ring S=({a.prime},h0,g0),('+','.join(names)+'),lp;',
               'ideal H=fglm(R,G);',
               f'write("{base}.lex.txt",H);',
               'print("LEX_SIZE "+string(size(H))+" MULT "+string(mult(H)));','}']
    body+=['print("COMPLETED_GENERIC_GB");','quit;']
    script=Path(str(base)+'.sing');script.write_text('\n'.join(body)+'\n')
    print('source',hashlib.sha256(source.read_bytes()).hexdigest(),'script',hashlib.sha256(script.read_bytes()).hexdigest(),
          'stage',a.stage,'prime',a.prime,'order',a.order,'vars',names,'seconds',a.seconds,flush=True)
    if a.generate_only:return
    log=Path(str(base)+'.solver.txt');start=time.monotonic();limit=False;last=0
    with log.open('w') as out:
        child=subprocess.Popen(['Singular','-q',str(script)],stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
        print('CHILD_PID',child.pid,flush=True)
        while child.poll() is None:
            elapsed=time.monotonic()-start
            if elapsed-last>=60:
                status=Path('/proc')/str(child.pid)/'status'
                mem=[s.strip() for s in status.read_text().splitlines() if s.startswith(('VmRSS:','VmPeak:'))] if status.exists() else []
                print('RUNNING',round(elapsed,1),' '.join(mem),'solver_bytes',log.stat().st_size,flush=True);last=elapsed
            if elapsed>=a.seconds:
                limit=True;os.killpg(child.pid,signal.SIGTERM)
                try:child.wait(timeout=10)
                except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
                break
            time.sleep(2)
    elapsed=time.monotonic()-start
    raw=log.read_text(errors='replace')
    fatal=fatal_messages(raw)
    completed=child.returncode==0 and 'COMPLETED_GENERIC_GB' in raw and not fatal and 'INPUT_REMAINDER_SIZE 0' in raw
    for line in raw.splitlines():
        if any(mark in line for mark in ['INPUT_ROWS','INTERRED_ROWS','GENERIC_DIM','INPUT_REMAINDER','LEX_SIZE','COMPLETED','error','memory','?']):print(line[:1000],flush=True)
    artifacts=[]
    for suffix in ('.basis.txt','.lex.txt','.solver.txt'):artifacts+=retain(Path(str(base)+suffix))
    status={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41','completed':completed,'local_limit':limit or bool(fatal),'fatal_log_messages':fatal,'returncode':child.returncode,
            'elapsed':elapsed,'artifacts':artifacts,'prime':a.prime,'stage':a.stage,'order':a.order}
    Path(str(base)+'.status.json').write_text(json.dumps(status,indent=2)+'\n')
    print('STATUS',status,flush=True)
    if not completed:
        print('RESOURCE_OR_SOLVER_INTERRUPTION: retain formulation and escalate; not a mathematical result.',flush=True)
        raise SystemExit(75)
if __name__=='__main__':main()
