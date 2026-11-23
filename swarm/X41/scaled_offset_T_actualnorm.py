# Last updated 2026-11-22 21:05 by X41 (Codex), moving-family assistant
"""Actual constant-row norm after eliminating the nonzero scalar offset.

The RSS scheduling cap is monitored in a parent process; any interruption
preserves the completed target and means scheduling only, never a result.
"""
import argparse,gzip,hashlib,json,multiprocessing,resource,subprocess,time,traceback
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def load_target(tag):
    path=HERE/'runs'/(tag+'.json.gz')
    if path.exists():
        raw=path.read_bytes();artifact={'file':path.name,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
    else:
        path=HERE/'runs'/(tag+'.manifest.json');manifest=json.loads(path.read_text());parts=[]
        for part in manifest['parts']:
            piece=(HERE/'runs'/part['name']).read_bytes();assert hashlib.sha256(piece).hexdigest()==part['sha256'];assert len(piece)==part['bytes'];parts.append(piece)
        raw=b''.join(parts);assert hashlib.sha256(raw).hexdigest()==manifest['assembled_sha256']
        artifact={'manifest':path.name,'assembled_sha256':manifest['assembled_sha256'],'bytes':len(raw)}
    target=json.loads(gzip.decompress(raw))
    for name,digest in target['source_sha256'].items():assert hashlib.sha256((HERE/'runs'/name).read_bytes()).hexdigest()==digest
    return target,artifact

def worker(row,resume,smoke,queue):
    start=time.monotonic();tag=f'scaled_offset_T_actualnorm{row}'+('_smoke' if smoke else '')
    try:
        if resume or smoke:
            target,target_artifact=load_target(f'scaled_offset_T_actualnorm{row}_target');names=target['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
            b,r,z=c.gens();P=parse(target['P'],c,names)
            if smoke:P=b**3-2;S=b+1
            else:S=parse(target['norm_target'],c,names)
            print('RESUMED_VERIFIED_TARGET',target_artifact,'P_terms',len(P),'target_terms',len(S),'smoke',smoke,flush=True)
        else:
            target,target_artifact,P,S=compose_target(row,tag,start)
            names=target['names'];c=P.context();b,r,z=c.gens()
        pdegree=int(P.degrees()[0]);leading=c.from_dict({(0,m[1],m[2]):co for m,co in P.to_dict().items() if m[0]==pdegree})
        N=P.resultant(S,'b');print('NORM_COMPLETE terms',len(N),'degrees',N.degrees(),'elapsed',round(time.monotonic()-start,3),flush=True)
        if smoke:assert N==3
        out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','names':names,
             'target_artifact':target_artifact,'norm':str(N),'identity':'norm=Res_b(P,norm_target), all parameter factors retained.',
             'P_leading_coefficient':str(leading),'P_degree':pdegree,'parameter_chart_guard':str(z*r*(r+8)*(r+16)*(r-2)*(r-8)*(2*r-3*z+6)),
             'scalar_coordinate_guard_Q':target['Q'],'removed_parameter_unit':target['removed_parameter_unit'],
             'leading_coefficient_note':'Recorded, not inverted by this direct resultant calculation; its vanishing locus remains for later interpretation.',
             'driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'smoke_control':smoke,'scope':target['scope']}
        if smoke:out.update({'smoke_P':str(P),'smoke_target':str(S),'smoke_expected_resultant':'3'})
        artifact=save_payload(tag,out);queue.put({'updated':out['updated'],'status':'completed','artifact':artifact,'target_artifact':target_artifact,
             'terms':len(N),'degrees':list(map(int,N.degrees())),'seconds':time.monotonic()-start,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'smoke_control':smoke})
    except BaseException as exc:traceback.print_exc();queue.put({'status':'error','error':repr(exc),'seconds':time.monotonic()-start})

def compose_target(row,tag,start):
        paths=[HERE/'runs'/p for p in ['scaled_offset_T_compact.json.gz','scaled_offset_T_compact_row0.json.gz',f'scaled_offset_T_compact_row{row}.json.gz']]
        model,f0,g=[json.loads(gzip.decompress(p.read_bytes())) for p in paths];names=model['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
        b,r,z=c.gens();one,zero=c.constant(1),c.constant(0);q=2*r-3*z+6
        P=parse(model['P'],c,names);L=parse(f0['delta_coefficients'][1],c,names);Q=parse(f0['delta_coefficients'][2],c,names)
        coeffs=[parse(s,c,names) for s in g['delta_coefficients']];degree=len(coeffs)-1;S=coeffs[-1]
        for j in range(degree-1,-1,-1):
            S=-L*S+coeffs[j]*Q**(degree-j)
            print('COMPOSE row',row,'step',j,'terms',len(S),'degrees',S.degrees(),'elapsed',round(time.monotonic()-start,3),flush=True)
        raw=S;unit=one
        for factor in [r,z,r+8,r+16,r-2,r-8,q]:
            while True:
                quotient,remainder=divmod(S,factor)
                if remainder:break
                unit*=factor;S=quotient
        assert raw==unit*S
        stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
        target={'updated':stamp+' by X41 (Codex)','names':names,'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                'row':row,'P':str(P),'L':str(L),'Q':str(Q),'degree_delta':degree,'removed_parameter_unit':str(unit),'norm_target':str(S),
                'identity':'Q^degree_delta*G(delta=−L/Q)=removed_parameter_unit*norm_target',
                'scope':'Necessary on the scalar chart delta!=0,Q!=0; Q=0, kernel-chartzero and leading-cubiczero are separate.'}
        target_artifact=save_payload(tag+'_target',target)
        print('TARGET_SAVED',target_artifact,'terms',len(S),'degrees',S.degrees(),flush=True)
        return target,target_artifact,P,S

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--row',type=int,choices=[4,7],required=True);ap.add_argument('--rss-mb',type=int,default=200)
    ap.add_argument('--resume-target',action='store_true');ap.add_argument('--smoke',action='store_true')
    ap.add_argument('--seconds',type=int,default=840);args=ap.parse_args();ctx=multiprocessing.get_context('fork');queue=ctx.Queue()
    proc=ctx.Process(target=worker,args=(args.row,args.resume_target,args.smoke,queue));start=time.monotonic();proc.start();peak=0;reason=None;last=0
    while proc.is_alive():
        elapsed=time.monotonic()-start
        try:rss=int(next(v for v in (Path('/proc')/str(proc.pid)/'status').read_text().splitlines() if v.startswith('VmRSS:')).split()[1]);peak=max(peak,rss)
        except (FileNotFoundError,StopIteration):rss=0
        if rss>args.rss_mb*1024:reason='light RSS scheduling bound crossed'
        if elapsed>args.seconds:reason='scheduled local runtime budget reached'
        if reason:
            proc.terminate();proc.join(3)
            if proc.is_alive():proc.kill();proc.join()
            break
        if elapsed-last>=15:print('MONITOR',round(elapsed,1),'rss_kb',rss,flush=True);last=elapsed
        time.sleep(.05)
    proc.join();result=queue.get(timeout=2) if not queue.empty() else {'status':'resource_interruption' if reason else 'worker_failed','reason':reason,'exitcode':proc.exitcode}
    result.update({'monitor_peak_rss_kb':peak,'monitor_seconds':time.monotonic()-start,'scope':'Resource interruption is scheduling evidence only; no mathematical conclusion.'})
    result.setdefault('updated',subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)')
    tag=f'scaled_offset_T_actualnorm{args.row}'+('_smoke' if args.smoke else '')
    (HERE/'runs'/(tag+'.status.json')).write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('FINAL_STATUS',json.dumps(result,separators=(',',':')),flush=True)
    if result['status']!='completed':raise SystemExit(3)

if __name__=='__main__':main()
