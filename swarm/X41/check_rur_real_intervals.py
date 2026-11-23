# Last updated 2026-11-22 23:35 by X41 (Codex), independent assistant
"""Independent Python-integer Descartes/continued-fraction real root isolation.
No FLINT root-count function, no Sturm chain. Checkpoints positive intervals
before negative isolation; resource interruptions retain mathematical status.
"""
import argparse,gzip,hashlib,json,multiprocessing,os,subprocess,time,traceback
from fractions import Fraction
from pathlib import Path
HERE=Path(__file__).resolve().parent
def read(path):
    data=json.loads(gzip.decompress(path.read_bytes()))
    if 'serialized_json_parts' not in data:return data
    parts=[]
    for r in data['serialized_json_parts']:
        blob=(path.parent/r['file']).read_bytes();assert hashlib.sha256(blob).hexdigest()==r['sha256'];parts.append(gzip.decompress(blob))
    raw=b''.join(parts);assert hashlib.sha256(raw).hexdigest()==data['serialized_sha256'];return json.loads(raw)
def stamp():return subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
def sign_at(cs,x):
    a,b=x.numerator,x.denominator;value=cs[-1];power=1
    for c in reversed(cs[:-1]):power*=b;value=value*a+c*power
    return (value>0)-(value<0)
def worker(queue):
    try:
        os.environ['SYMPY_GROUND_TYPES']='python'
        from sympy import Poly,Symbol,ZZ
        from sympy.external.gmpy import GROUND_TYPES
        assert GROUND_TYPES=='python';t=Symbol('t');start=time.monotonic();source=HERE/'runs/rur_candidate_P.json.gz';data=read(source);cs=list(map(int,data['primitive_integer_coefficients']));assert len(cs)==807 and cs[0]
        # Asymmetric controls check orientation, endpoint exclusion and multiplicity mode.
        controls=[((t+2)*(t-1)*(t-3)*(t*t+1),2),((t+1)*(t+3)*(t-2),1),(t*t+1,0),(t*t-2,1)]
        for f,count in controls:assert len(Poly(f,t,domain=ZZ).intervals(inf=0,fast=True,sqf=True))==count
        print('PYTHON_INTEGER_SYMPY_DESCARTES_CONTROLS_PASS',flush=True)
        results={};out={'updated':stamp(),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'ground_types':GROUND_TYPES,'method':'SymPy exact continued-fraction/Descartes isolation over native Python ZZ; native homogeneous integer endpoint-sign replay','degree':806,'complete':False}
        for name,values in [('positive',cs),('negative',[c*(-1)**i for i,c in enumerate(cs)])]:
            print('BEGIN_ISOLATION',name,'seconds',round(time.monotonic()-start,2),flush=True);P=Poly.from_list(list(reversed(values)),gens=t,domain=ZZ);intervals=P.intervals(inf=0,fast=True,sqf=True);rows=[];last=Fraction(0)
            for a,b in intervals:
                a,b=Fraction(str(a)),Fraction(str(b));assert 0<=a<b and a>=last;last=b;sa,sb=sign_at(values,a),sign_at(values,b);assert sa*sb==-1
                rows.append({'lower':str(a),'upper':str(b),'endpoint_signs':[sa,sb]})
            results[name]=rows;out.update(updated=stamp(),counts={k:len(v) for k,v in results.items()},intervals=results,seconds=time.monotonic()-start)
            (HERE/'runs/check_rur_real_intervals.json').write_text(json.dumps(out,indent=2)+'\n');print('ISOLATED',name,len(rows),'seconds',round(time.monotonic()-start,2),flush=True)
        assert len(results['positive'])==34 and len(results['negative'])==38
        primary=HERE/'runs/rur_real_count_vca.json.gz';d=read(primary);assert d['source_sha256']==out['source_sha256'] and d['positive_t_roots']==34 and d['negative_t_roots']==38
        out.update(updated=stamp(),complete=True,primary_count_certificate_sha256=hashlib.sha256(primary.read_bytes()).hexdigest(),positive_t_roots=34,negative_t_roots=38,real_reconstructed_parameter_pairs=68,scope='Independent exact complete real isolation of explicit P806, with disjoint rational intervals and native opposite endpoint signs. Positive intervals give all68 real reconstructed parameter pairs after g=±sqrt(t). Elliptic signs require separate coordinate analysis; no full-Gamma completeness claimed.')
        (HERE/'runs/check_rur_real_intervals.json').write_text(json.dumps(out,indent=2)+'\n');queue.put({'status':'complete','counts':out['counts'],'seconds':time.monotonic()-start})
    except BaseException as exc:traceback.print_exc();queue.put({'status':'error','error':repr(exc)})
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=10500);ap.add_argument('--rss-kb',type=int,default=200000);args=ap.parse_args();ctx=multiprocessing.get_context('fork');queue=ctx.Queue();child=ctx.Process(target=worker,args=(queue,));child.start();start=time.monotonic();last=0;peak=0;reason=None
    def rss(pid):
        try:return int(next(s for s in Path('/proc',str(pid),'status').read_text().splitlines() if s.startswith('VmRSS:')).split()[1])
        except (OSError,StopIteration):return 0
    while child.is_alive():
        current=rss(os.getpid())+rss(child.pid);peak=max(peak,current);elapsed=time.monotonic()-start
        if current>args.rss_kb:reason='RESOURCE INTERRUPTION: auxiliary actual-RSS scheduling boundary'
        if elapsed>args.seconds:reason='RESOURCE INTERRUPTION: scheduled full local allowance'
        if reason:child.terminate();child.join(5);break
        if elapsed-last>=30:print('MONITOR',round(elapsed,1),'total_RSS_KB',current,flush=True);last=elapsed
        time.sleep(.05)
    if child.is_alive():child.kill()
    child.join();out=queue.get(timeout=2) if not queue.empty() else {'status':'resource_interruption' if reason else 'worker_failed','reason':reason,'returncode':child.exitcode};out.update(updated=stamp(),peak_total_RSS_KB=peak,monitor_seconds=time.monotonic()-start);(HERE/'runs/check_rur_real_intervals.status.json').write_text(json.dumps(out,indent=2)+'\n');print('FINAL_STATUS',out,flush=True)
    if out['status']!='complete':raise SystemExit(75)
if __name__=='__main__':main()
