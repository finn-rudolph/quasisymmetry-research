# Last updated 2026-11-22 16:49 by X41 (Codex), moving-family assistant
"""Exact conditional stage11 norm; lightweight allocation with explicit escalation.
Run through swarm/sw run X41. --index selects one of the two nonzero residues.
"""
import argparse,atexit,gzip,hashlib,json,os,resource,signal,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def pack(path):
    if path.stat().st_size<=1900000:return [path.name]
    gz=Path(str(path)+'.gz')
    with path.open('rb') as src,gzip.open(gz,'wb') as dst:
        while chunk:=src.read(1024*1024):dst.write(chunk)
    sha=hashlib.sha256()
    with path.open('rb') as src:
        while chunk:=src.read(1024*1024):sha.update(chunk)
    print('PACK original',path.name,'bytes',path.stat().st_size,'sha256',sha.hexdigest(),flush=True)
    path.unlink()
    if gz.stat().st_size<=1900000:return [gz.name]
    pieces=[]
    with gz.open('rb') as src:
        i=0
        while chunk:=src.read(1800000):
            p=Path(str(gz)+f'.part{i:03d}');p.write_bytes(chunk);pieces.append(p.name);i+=1
    gz.unlink();return pieces

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,choices=(0,1),default=0)
    ap.add_argument('--monitor-seconds',type=int,default=10800);args=ap.parse_args()
    assert args.monitor_seconds>0
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    monitor_path=HERE/'runs'/f'stage11_norm{args.index}.monitor.txt'
    monitor_code='deadline=$((SECONDS+$2)); while kill -0 "$1" 2>/dev/null && ((SECONDS<deadline)); do date "+%Y-%m-%d %H:%M:%S"; awk \'/^VmRSS:|^VmPeak:/ {print}\' "/proc/$1/status"; sleep 10; done'
    monitor_log=monitor_path.open('w')
    monitor=subprocess.Popen(['bash','-c',monitor_code,'monitor',str(os.getpid()),str(args.monitor_seconds)],stdout=monitor_log,stderr=subprocess.STDOUT,start_new_session=True)
    def stop_monitor():
        if monitor.poll() is None:os.killpg(monitor.pid,signal.SIGTERM)
        monitor.wait();monitor_log.close()
    atexit.register(stop_monitor)
    start=time.time();path=HERE/'runs'/'graph_stage11.json';d=json.loads(path.read_text())
    names=d['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    h,g,x,y=ctx.gens();parse=lambda s:parse_generic(s,ctx,names)
    P=parse(d['P']);rows=[r for r in d['residuals'] if r['remainder']!='0']
    assert len(rows)==2
    R=parse(rows[args.index]['remainder'])
    print('BEGIN norm',args.index,rows[args.index]['labels'],'Pterms',len(P),'Rterms',len(R),
          'Pdegree',P.degrees()[2],'Rdegree',R.degrees()[2],'memory_limit','lane wrapper only',flush=True)
    norm=P.resultant(R,'a2v')
    assert norm and not any(norm.degrees()[2:])
    print('NORM terms',len(norm),'total_degree',norm.total_degree(),'seconds',round(time.time()-start,3),
          'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    base=HERE/'runs'/f'stage11_norm{args.index}'
    raw=Path(str(base)+'.poly.txt');raw.write_text(str(norm)+'\n');rawfiles=pack(raw)
    known=[h,g,g+8*h,g+16*h,g-2*h,g-8*h,g+6*h]
    for text,m in d['graph_resultant_factorization']['factors']:
        f=parse(text)
        if f.total_degree()>1:known.append(f)
    rest=norm;removed=[]
    for f in known:
        exponent=0
        while not rest.gcd(f).is_constant():
            rest=rest/f;exponent+=1
        if exponent:removed.append({'factor':str(f),'exponent':exponent})
    primitive_rest=primitive(rest);scalar=rest/primitive_rest
    assert scalar.is_constant()
    reconstructed=primitive_rest*scalar
    for item in removed:reconstructed*=parse(item['factor'])**item['exponent']
    assert reconstructed==norm
    print('STRIPPED terms',len(primitive_rest),'degree',primitive_rest.total_degree(),'removed',
          [(('E41' if len(v['factor'])>100 else v['factor']),v['exponent']) for v in removed],
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    factorization=None
    if len(primitive_rest)<20000 and primitive_rest.total_degree()<=200:
        co,fs=primitive_rest.factor()
        factorization={'content':str(co),'factors':[[str(f),int(e)] for f,e in fs]}
        print('REMAINING_FACTORS',[(int(f.total_degree()),len(f),int(e)) for f,e in fs],
              'seconds',round(time.time()-start,3),flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    output={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'index':args.index,'row_labels':rows[args.index]['labels'],'norm_artifacts':rawfiles,
            'removed_parameter_factors':removed,'scalar':str(scalar),'remaining':str(primitive_rest),
            'remaining_factorization':factorization,'norm_degree':int(norm.total_degree()),'norm_terms':len(norm),
            'scope':'Necessary parameter norm for CONDITIONAL normalized resonance. Known guards and graphE41 removed only on their invertible chart.'}
    out=Path(str(base)+'.json');out.write_text(json.dumps(output,separators=(',',':'))+'\n')
    files=pack(out)
    print('DONE metadata',files,'elapsed',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
if __name__=='__main__':main()
