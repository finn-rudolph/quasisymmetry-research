# Last updated 2026-11-22 23:35 by X41 (Codex)
"""Certified complex root balls and real elliptic classification of the RUR.

Uses rigorous Arb balls; independent real-root isolation remains a separate
check. Monitored light-work scope, full long timeout, bounded checkpoints.
"""
import argparse,hashlib,json,math,multiprocessing,resource,subprocess,time,traceback
from fractions import Fraction
from pathlib import Path
from flint import fmpz_poly,arb_poly,ctx
from rur_newton import read_checkpoint,write_checkpoint
from rur_exact_source import integer_poly
HERE=Path(__file__).resolve().parent

def bounds(a):return [str(a.lower().fmpq()),str(a.upper().fmpq())]
def worker(bits,queue):
    try:
        start=time.monotonic();ctx.prec=bits;src=HERE/'runs/rur_candidate_P.json.gz';d=read_checkpoint(src)
        P=fmpz_poly(list(map(int,d['primitive_integer_coefficients'])));assert P.degree()==806 and P[0]
        print('BEGIN_ARB_ROOTS','degree',P.degree(),'precision',bits,flush=True)
        roots=P.complex_roots(verbose=True);assert len(roots)==806 and all(m==1 for c,m in roots)
        # Save all isolated balls before coordinate evaluation.
        records=[{'real':bounds(c.real),'imag':bounds(c.imag),'multiplicity':m,'exactly_real':c.imag.is_zero()} for c,m in roots]
        sourceH=HERE/'runs/rur_smooth_NH_k1024.json.gz';hh=read_checkpoint(sourceH)
        N,den=integer_poly([Fraction(v['value']) for v in hh['coefficient_candidates']]);L=int(P.leading_coefficient());g=math.gcd(L,den)
        N*=L//g;D=P.derivative()*(den//g);Np=arb_poly(N);Dp=arb_poly(D);positive=negative=elliptic=nonelliptic=unresolved=0
        for (c,m),rec in zip(roots,records):
            if not c.imag.is_zero():continue
            x=c.real
            if x>0:
                positive+=1;dd=Dp(x);nn=Np(x)
                if dd.contains(0):rec['elliptic_status']='unresolved_denominator';unresolved+=1;continue
                ratio=nn/dd;gg=x.sqrt();hh=ratio*gg;criterion=1-4*ratio
                rec.update(t=x.str(35),positive_g=gg.str(35),corresponding_h=hh.str(35),H_bounds=bounds(ratio),elliptic_criterion_bounds=bounds(criterion))
                if criterion>0:elliptic+=1;rec['elliptic_status']='elliptic'
                elif criterion<0:nonelliptic+=1;rec['elliptic_status']='nonelliptic'
                else:unresolved+=1;rec['elliptic_status']='unresolved_sign'
            elif x<0:negative+=1
            else:raise AssertionError('Real root ball does not separate zero')
        out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
          'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (src,sourceH)},'precision_bits':bits,
          'roots':records,'positive_t_roots':positive,'negative_t_roots':negative,
          'elliptic_sign_orbits':elliptic,'nonelliptic_sign_orbits':nonelliptic,'unresolved_sign_orbits':unresolved,
          'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          'scope':'Primary rigorous Arb root isolation and interval classification of the proved RUR component. Every positive t gives both simultaneous signs of(h,g); elliptic iff H=h/g<1/4. Independent root/interval audit pending; not all full Gamma11 unless noncandidate components are separately excluded.'}
        write_checkpoint(HERE/'runs'/f'rur_complex_isolate_b{bits}.json.gz',out)
        queue.put({'status':'complete',**{k:v for k,v in out.items() if k!='roots'}})
    except BaseException as exc:traceback.print_exc();queue.put({'status':'error','error':repr(exc)})

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bits',type=int,default=1024);ap.add_argument('--rss-mb',type=int,default=200);ap.add_argument('--seconds',type=int,default=10600);a=ap.parse_args()
    c=multiprocessing.get_context('fork');queue=c.Queue();proc=c.Process(target=worker,args=(a.bits,queue));proc.start();start=time.monotonic();last=0;peak=0;reason=None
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
    (HERE/'runs'/f'rur_complex_isolate_b{a.bits}.status.json').write_text(json.dumps(out,indent=2)+'\n');print('FINAL_STATUS',out,flush=True)
    if out['status']!='complete':raise SystemExit(75)
if __name__=='__main__':main()
