# Last updated 2026-11-22 20:55 by X41 (Codex), moving-family assistant
"""Sequential exact cubic norms with an RSS-only light scheduling monitor.

A scheduling interruption is recorded explicitly and is not a mathematical result.
The parent process and worker inherit the swarm wrapper's CPU/thread limits.
"""
import argparse,gzip,hashlib,json,multiprocessing,os,resource,subprocess,time,traceback
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def save_payload(tag,out):
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
    if len(payload)<2000000:
        dest=HERE/'runs'/(tag+'.json.gz');dest.write_bytes(payload);return {'file':dest.name,'sha256':hashlib.sha256(payload).hexdigest(),'bytes':len(payload)}
    parts=[]
    for i in range(0,len(payload),1500000):
        dest=HERE/'runs'/(tag+'.json.gz.part'+str(i//1500000));piece=payload[i:i+1500000];dest.write_bytes(piece)
        parts.append({'name':dest.name,'sha256':hashlib.sha256(piece).hexdigest(),'bytes':len(piece)})
    manifest={'updated':out['updated'],'parts':parts,'assembled_sha256':hashlib.sha256(payload).hexdigest(),
              'format':'Concatenate binary parts, verify hash, gzip-decompress, JSON-decode.'}
    dest=HERE/'runs'/(tag+'.manifest.json');dest.write_text(json.dumps(manifest,separators=(',',':'))+'\n')
    return {'manifest':dest.name,'assembled_sha256':manifest['assembled_sha256'],'bytes':len(payload)}

def worker(index,queue):
    start=time.monotonic();tag='scaled_offset_T_norm_'+['L','J','V','factors'][index]
    try:
        if index==3:
            names=['b','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);records=[];norms={};hashes={}
            for label in ['L','J','V']:
                path=HERE/'runs'/('scaled_offset_T_norm_'+label+'.json.gz');data=json.loads(gzip.decompress(path.read_bytes()))
                N=parse(data['norm'],c,names);norms[label]=N;hashes[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
                unit,factors=N.factor();check=c.constant(unit)
                for f,e in factors:check*=f**e
                assert check==N
                records.append({'target':label,'unit':str(unit),'factors':[[str(f),int(e)] for f,e in factors]})
                print('FACTORS',label,[(len(f),int(e),list(map(int,f.degrees()))) for f,e in factors],flush=True)
            gcds=[]
            for left,right in [('L','J'),('L','V'),('J','V')]:
                G=norms[left].gcd(norms[right]);unit,factors=G.factor()
                gcds.append({'pair':[left,right],'gcd':str(G),'quotients':[str(norms[left]/G),str(norms[right]/G)],
                             'unit':str(unit),'factors':[[str(f),int(e)] for f,e in factors]})
                print('GCD',left,right,[(len(f),int(e),list(map(int,f.degrees()))) for f,e in factors],flush=True)
            stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
            out={'updated':stamp+' by X41 (Codex)','names':names,'source_sha256':hashes,'factorizations':records,'gcds':gcds,
                 'scope':'Exact unstripped resultant factorizations/gcds. A parameter polynomial gcd must be interpreted geometrically, not as an ideal unit assertion.'}
            artifact=save_payload(tag,out);queue.put({'updated':out['updated'],'status':'completed','target':'factors','artifact':artifact,
                   'seconds':time.monotonic()-start,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss});return
        pp=HERE/'runs/scaled_offset_T_compact.json.gz';rp=HERE/'runs/scaled_offset_T_compact_row0.json.gz'
        d=json.loads(gzip.decompress(pp.read_bytes()));row=json.loads(gzip.decompress(rp.read_bytes()))
        names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
        P=parse(d['P'],c,names);L=parse(row['delta_coefficients'][1],c,names);Q=parse(row['delta_coefficients'][2],c,names)
        scalar,factors=Q.factor();J=next(f for f,e in factors if len(f)==399);V=next(f for f,e in factors if len(f)==133)
        target=[L,J,V][index];print('WORKER',os.getpid(),'TARGET',tag,'P_terms',len(P),'target_terms',len(target),flush=True)
        N=P.resultant(target,'b');assert not N or int(N.degrees()[0])==0
        print('RESULTANT_COMPLETE',tag,'terms',len(N),'degrees',N.degrees(),'elapsed',round(time.monotonic()-start,3),flush=True)
        stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
        out={'updated':stamp+' by X41 (Codex)','names':names,'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [pp,rp]},
             'target_name':['L','J','V'][index],'P':str(P),'target':str(target),'norm':str(N),
             'identity':'norm=Res_b(P,target), with the full, unstripped parameter polynomial retained.',
             'Q_factorization':{'unit':str(scalar),'factors':[[str(f),int(e)] for f,e in factors]},
             'scope':'Exact resultant, not a common-sheet or full-incidence conclusion. q=0, cubic-leadingzero and U=0 charts remain separate.'}
        artifact=save_payload(tag,out)
        meta={'updated':out['updated'],'status':'completed','target':['L','J','V'][index],'artifact':artifact,
              'terms':len(N),'degrees':list(map(int,N.degrees())),'seconds':time.monotonic()-start,
              'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        queue.put(meta)
    except BaseException as exc:
        traceback.print_exc();queue.put({'status':'error','error':repr(exc),'seconds':time.monotonic()-start})

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--index',type=int,choices=[0,1,2,3],required=True)
    ap.add_argument('--rss-mb',type=int,default=200);ap.add_argument('--seconds',type=int,default=840);args=ap.parse_args()
    ctx=multiprocessing.get_context('fork');queue=ctx.Queue();proc=ctx.Process(target=worker,args=(args.index,queue));start=time.monotonic();proc.start()
    last=0;peak=0;reason=None
    while proc.is_alive():
        elapsed=time.monotonic()-start
        try:
            fields=(Path('/proc')/str(proc.pid)/'status').read_text().splitlines();line=next(v for v in fields if v.startswith('VmRSS:'));rss=int(line.split()[1]);peak=max(peak,rss)
        except (FileNotFoundError,StopIteration):rss=0
        if rss>args.rss_mb*1024:reason='light RSS scheduling bound crossed'
        if elapsed>args.seconds:reason='scheduled local runtime budget reached'
        if reason:
            proc.terminate();proc.join(3)
            if proc.is_alive():proc.kill();proc.join()
            break
        if elapsed-last>=15:print('MONITOR elapsed',round(elapsed,1),'rss_kb',rss,flush=True);last=elapsed
        time.sleep(.05)
    proc.join()
    result=queue.get(timeout=2) if not queue.empty() else {'status':'resource_interruption' if reason else 'worker_failed','reason':reason,'exitcode':proc.exitcode}
    result.update({'monitor_peak_rss_kb':peak,'monitor_seconds':time.monotonic()-start,'soft_scope_MB':args.rss_mb,
                   'interruption_interpretation':'Any resource interruption is scheduling evidence only; no mathematical result.'})
    result.setdefault('updated',subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)')
    tag='scaled_offset_T_norm_'+['L','J','V','factors'][args.index]
    (HERE/'runs'/(tag+'.status.json')).write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('FINAL_STATUS',json.dumps(result,separators=(',',':')),flush=True)

if __name__=='__main__':main()
