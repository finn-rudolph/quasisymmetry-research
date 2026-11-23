# Last updated 2026-11-22 22:33 by X41 (Codex), moving-family assistant
"""Implicit Sylvester resultants: exact pencils and global assignment bounds."""
import argparse,gzip,hashlib,json,math,multiprocessing,resource,subprocess,time,traceback
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpz_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
from scaled_offset_T_pencil import assignment_dual,determinant
HERE=Path(__file__).resolve().parent

def worker(model,fixed,value,queue):
    start=time.monotonic();tag='scaled_offset_resultant_'+model+'_'+fixed+str(value)
    try:
        path=HERE/'runs'/({'A18':'scaled_offset_A18.json.gz','A18extra':'scaled_offset_A18_extra.json.gz','bfree':'scaled_offset_bmodule_support.json.gz','bfreecross':'scaled_offset_bmodule_support.json.gz','bfreelocal':'scaled_offset_bfree_local_minors.json.gz','bfreefull':'scaled_offset_bfree_full_minors.json.gz','bfreeprofile':'offT74_profile_minor.json.gz'}[model])
        d=json.loads(gzip.decompress(path.read_bytes()));names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
        if model=='bfreeprofile':
            G=c.constant(1);polynomials=[parse(d['old_cofactors'][0],c,names),parse(d['cofactor'],c,names)]
        else:
            G=parse(d['gcd'],c,names);records=d['anchored_minors'] if model.startswith('A18') else d['determinants']
            polynomials=[parse(rec['determinant'],c,names)/G for rec in records]
        pc=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex)
        def coefficients(f):return [pc.from_dict({m[1:]:co for m,co in f.to_dict().items() if m[0]==j}) for j in range(int(f.degrees()[0])+1)]
        fixedindex=['r','z'].index(fixed);free=1-fixedindex
        def evaluate(f):
            dd={}
            for m,co in f.to_dict().items():dd[m[free]]=dd.get(m[free],fmpq(0))+co*value**m[fixedindex]
            return fmpq_poly([dd.get(j,0) for j in range(max(dd,default=-1)+1)])
        outrows=[];dets=[]
        for pair in ([(0,1)] if model=='bfreeprofile' else [(0,2)] if model=='bfreelocal' else [(0,3)] if model=='bfreecross' else [(0,1),(0,2)]):
            a,b=[coefficients(polynomials[j]) for j in pair];m,n=len(a)-1,len(b)-1;size=m+n;zero=pc.constant(0)
            rows=[[zero]*i+a+[zero]*(n-1-i) for i in range(n)]+[[zero]*i+b+[zero]*(m-1-i) for i in range(m)]
            weights=[[int(f.degrees()[free]) if f else -100000 for f in row] for row in rows]
            ur,vc,bound=assignment_dual(weights);matrix=[];denoms=[]
            for row in rows:
                vals=[evaluate(f) for f in row];den=1
                for f in vals:
                    for co in f.coeffs():den=math.lcm(den,int(co.q))
                denoms.append(den);matrix.append([fmpz_poly([int((co*den).p) for co in f.coeffs()]) for f in vals])
            print('START',model,pair,'size',size,'bound',bound,flush=True);det=determinant(matrix);assert det;dets.append(det)
            outrows.append({'pair':pair,'eliminated_variable':names[0],'source_degrees':[m,n],'size':size,
                'global_degree_upper_bound':bound,'degree':int(det.degree()),'bound_attained':int(det.degree())==bound,
                'row_dual':ur,'column_dual':vc,'row_integer_denominators':list(map(str,denoms)),
                'coefficients_ascending':list(map(str,det.coeffs()))})
            checkpoint=save_payload(tag+'_pair'+str(pair[0])+str(pair[1]),{
                'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
                'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()},
                'model':model,'fixed':fixed,'value':value,'pencil':outrows[-1],
                'scope':'Completed exact individual pencil checkpoint; no unsaved second-pencil result is implied.'})
            print('CHECKPOINT',checkpoint,flush=True)
            print('COMPLETE',pair,'degree',det.degree(),'attained',int(det.degree())==bound,'seconds',round(time.monotonic()-start,3),flush=True)
        common=dets[0]
        for det in dets[1:]:common=common.gcd(det)
        print('GCD_DEGREE',common.degree(),flush=True)
        out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
             'model':model,'fixed':fixed,'value':value,'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest()},
             'source_common_removed':str(G),'pencils':outrows,'gcd_coefficients':list(map(str,common.coeffs())),
             'scope':'Exact resultant pencils. No common factor has been removed from these results; global parameter conclusions require proved global divisibility and degree attainment.'}
        artifact=save_payload(tag,out);queue.put({'status':'completed','artifact':artifact,'seconds':time.monotonic()-start,
             'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'gcd_degree':int(common.degree())})
    except BaseException as exc:traceback.print_exc();queue.put({'status':'error','error':repr(exc),'seconds':time.monotonic()-start})

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--model',choices=['A18','A18extra','bfree','bfreelocal','bfreecross','bfreefull','bfreeprofile'],required=True);ap.add_argument('--fixed',choices=['r','z'],required=True)
    ap.add_argument('--value',type=int,required=True);ap.add_argument('--rss-mb',type=int,default=200);ap.add_argument('--seconds',type=int,default=10600);args=ap.parse_args()
    ctx=multiprocessing.get_context('fork');queue=ctx.Queue();proc=ctx.Process(target=worker,args=(args.model,args.fixed,args.value,queue));start=time.monotonic();proc.start();peak=0;reason=None;last=0
    while proc.is_alive():
        elapsed=time.monotonic()-start
        try:rss=int(next(s for s in (Path('/proc')/str(proc.pid)/'status').read_text().splitlines() if s.startswith('VmRSS:')).split()[1]);peak=max(peak,rss)
        except (FileNotFoundError,StopIteration):rss=0
        if rss>args.rss_mb*1024:reason='Light RSS scheduling bound crossed'
        if elapsed>args.seconds:reason='Scheduled runtime reached'
        if reason:
            proc.terminate();proc.join(3)
            if proc.is_alive():proc.kill();proc.join()
            break
        if elapsed-last>=15:print('MONITOR',round(elapsed,1),'rss_kb',rss,flush=True);last=elapsed
        time.sleep(.05)
    proc.join();result=queue.get(timeout=2) if not queue.empty() else {'status':'resource_interruption' if reason else 'worker_failed','reason':reason}
    result.update({'monitor_peak_rss_kb':peak,'monitor_seconds':time.monotonic()-start,'scope':'Resource interruptions are scheduling only, never mathematical results.'})
    result['updated']=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
    tag='scaled_offset_resultant_'+args.model+'_'+args.fixed+str(args.value);(HERE/'runs'/(tag+'.status.json')).write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('FINAL_STATUS',json.dumps(result,separators=(',',':')),flush=True)
    if result['status']!='completed':raise SystemExit(3)

if __name__=='__main__':main()
