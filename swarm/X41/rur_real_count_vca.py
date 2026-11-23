# Last updated 2026-11-22 23:32 by X41 (Codex)
"""Light, monitored exact positive/negative counts by integer VCA subdivision.

Uses the public bundled FLINT unit-interval count, after a proved Mobius map.
Resource stops preserve status and are never mathematical results.
"""
import argparse,ctypes,hashlib,json,multiprocessing,resource,subprocess,time,traceback
from pathlib import Path
from flint import fmpz_poly
from rur_newton import read_checkpoint,write_checkpoint
from rur_real_count import ZPoly,library
HERE=Path(__file__).resolve().parent

def positive_count(cs,lib):
    # t=u/(1-u) sends 0<u<1 bijectively onto t>0. Endpoints are nonroots.
    assert cs[0] and cs[-1]
    x=fmpz_poly([0,1]);den=fmpz_poly([1,-1]);power=fmpz_poly([1]);q=fmpz_poly([cs[-1]])
    for c in reversed(cs[:-1]):power*=den;q=q*x+power*c
    assert q[0]==cs[0] and q(1)==cs[-1]
    C=ZPoly();lib.fmpz_poly_init(ctypes.byref(C))
    try:
        raw=(str(len(q))+'  '+' '.join(map(str,q.coeffs()))).encode()
        assert lib.fmpz_poly_set_str(ctypes.byref(C),raw)==0 and C.length==len(q)
        return int(lib.fmpz_poly_num_real_roots_0_1_vca(ctypes.byref(C)))
    finally:lib.fmpz_poly_clear(ctypes.byref(C))

def setup():
    path,lib=library();lib.fmpz_poly_num_real_roots_0_1_vca.argtypes=[ctypes.POINTER(ZPoly)];lib.fmpz_poly_num_real_roots_0_1_vca.restype=ctypes.c_long
    x=fmpz_poly([0,1])
    tests=[((x+2)*(x-1)*(x-3)*(x*x+1),(1,2)),((x+1)*(x+3)*(x-2),(2,1)),(x*x+1,(0,0)),(x*x-2,(1,1))]
    for f,(negative,positive) in tests:
        cs=list(map(int,f.coeffs()));assert positive_count(cs,lib)==positive
        assert positive_count([c*(-1)**i for i,c in enumerate(cs)],lib)==negative
    print('SELFTEST_PASS','unit_interval_VCA','positive_negative_Mobius','four_polynomials',flush=True)
    return path,lib

def worker(queue):
    try:
        start=time.monotonic();path,lib=setup();src=HERE/'runs/rur_candidate_P.json.gz';data=read_checkpoint(src)
        assert data['squarefree_over_Q'];cs=list(map(int,data['primitive_integer_coefficients']))
        print('BEGIN_POSITIVE','degree',len(cs)-1,flush=True);positive=positive_count(cs,lib)
        print('POSITIVE_COUNT',positive,'seconds',round(time.monotonic()-start,3),flush=True)
        print('BEGIN_NEGATIVE',flush=True);negative=positive_count([c*(-1)**i for i,c in enumerate(cs)],lib)
        assert min(negative,positive)>=0 and (len(cs)-1-negative-positive)%2==0
        out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
          'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'library_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
          'method':'Exact fmpz_poly_num_real_roots_0_1_vca after Q(u)=(1-u)^806 P(u/(1-u)); same for P(-t).',
          'positive_t_roots':positive,'negative_t_roots':negative,'zero_t_roots':0,
          'real_reconstructed_parameter_pairs':2*positive,'seconds':time.monotonic()-start,
          'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          'scope':'Primary exact integer VCA count of the proved RUR component; independent count/interval certificate pending. Full Gamma11 can contain additional noncandidate points.'}
        write_checkpoint(HERE/'runs/rur_real_count_vca.json.gz',out);queue.put({'status':'complete',**out})
    except BaseException as exc:traceback.print_exc();queue.put({'status':'error','error':repr(exc)})

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--self-test',action='store_true');ap.add_argument('--rss-mb',type=int,default=200);ap.add_argument('--seconds',type=int,default=10600);a=ap.parse_args()
    if a.self_test:setup();return
    c=multiprocessing.get_context('fork');queue=c.Queue();proc=c.Process(target=worker,args=(queue,));proc.start();start=time.monotonic();last=0;peak=0;reason=None
    while proc.is_alive():
        elapsed=time.monotonic()-start
        try:rss=int(next(s for s in (Path('/proc')/str(proc.pid)/'status').read_text().splitlines() if s.startswith('VmRSS:')).split()[1]);peak=max(peak,rss)
        except (FileNotFoundError,StopIteration):rss=0
        if rss>a.rss_mb*1024:reason='auxiliary memory scheduling boundary'
        if elapsed>a.seconds:reason='scheduled time boundary'
        if reason:
            proc.terminate();proc.join(5)
            if proc.is_alive():proc.kill();proc.join()
            break
        if elapsed-last>=15:print('MONITOR',round(elapsed,1),'rss_kb',rss,flush=True);last=elapsed
        time.sleep(.05)
    proc.join();out=queue.get(timeout=2) if not queue.empty() else {'status':'resource_interruption' if reason else 'worker_failed','reason':reason,'returncode':proc.exitcode}
    out.update(updated=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',monitor_peak_rss_kb=peak,monitor_seconds=time.monotonic()-start)
    (HERE/'runs/rur_real_count_vca.status.json').write_text(json.dumps(out,indent=2)+'\n');print('FINAL_STATUS',out,flush=True)
    if out['status']!='complete':raise SystemExit(75)
if __name__=='__main__':main()
