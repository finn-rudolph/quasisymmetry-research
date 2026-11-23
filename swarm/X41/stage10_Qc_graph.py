# Last updated 2026-11-23 00:00 by X41 (Codex), structural assistant
"""Exact R/S double-graph tests; homogeneous substitution, bounded shards.

The outer process enforces the separately authorized auxiliary RSS boundary.
Every completed arithmetic identity is checkpointed before the next one.
"""
import gzip,json,time,hashlib,subprocess,resource,sys,argparse
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))

def worker():
    start=time.time();d=load('scaled_offset_T_Qcurve.json.gz');t=load('stage10_T_parameter.json.gz')
    names=['r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);r,z=c.gens()
    bc=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    def small(text):
        f=parse(text,bc,d['names']);assert f.degrees()[0]==0
        return c.from_dict({m[1:]:a for m,a in f.to_dict().items()})
    C,D,Q=[small(d[k]) for k in ['C','D','Qc']];q=2*r-3*z+6;den=C*q**2
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
         'graph':'B=-D/(C*q^2)','C':str(C),'D':str(D),'Qc':str(Q),'checks':[],'sources':{}}
    for s in ['scaled_offset_T_Qcurve.json.gz','stage10_T_parameter.json.gz']:
        out['sources'][s]=hashlib.sha256((H/'runs'/s).read_bytes()).hexdigest()
    cc=fmpq_mpoly_ctx.get(t['names'],ordering=Ordering.lex)
    case=next(x for x in t['cases'] if x['pair']==['R','S'])
    info=next(f for f,e in case['factors'] if f['term_count']==320)
    curve=sum((parse(load(s)['polynomial'],cc,t['names']) for s in info['sum_shards']),cc.constant(0))
    originalQ=c.from_dict({m[2:]:a for m,a in curve.to_dict().items()})
    ratio,remainder=divmod(originalQ,Q);assert not remainder and ratio.total_degree()==0
    out['Qc_ratio_to_stage10_factor']=str(ratio)
    def coefficients(text):
        f=parse(text,cc,t['names']);assert f.degrees()[0]==0
        return [c.from_dict({m[2:]:a for m,a in f.to_dict().items() if m[1]==j}) for j in range(int(f.degrees()[1])+1)]
    def storepoly(label,f):
        terms=list(f.to_dict().items());parts=[]
        for k in range(0,len(terms),500):
            part=c.from_dict(dict(terms[k:k+500]));filename='stage10_Qc_graph_'+label+'_'+str(k//500)+'.json.gz'
            packed=gzip.compress(json.dumps({'names':names,'polynomial':str(part)},separators=(',',':')).encode(),mtime=0)
            assert len(packed)<1900000;(H/'runs'/filename).write_bytes(packed);parts.append(filename)
        return {'term_count':len(f),'degrees':list(f.degrees()),'sha256_polynomial':hashlib.sha256(str(f).encode()).hexdigest(),'sum_shards':parts}
    def save():
        packed=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(packed)<1900000
        (H/'runs/stage10_Qc_graph.json.gz').write_bytes(packed)
    for key in ['R','S','J','L']:
        original=coefficients(t['substitutions'][key]['primitive'])
        for derivative in [0,1]:
            fs=original if derivative==0 else [(j+1)*original[j+1] for j in range(len(original)-1)]
            degree=len(fs)-1;num=fs[-1];power=c.constant(1)
            for j in range(degree-1,-1,-1):
                power*=den;num=num*(-D)+fs[j]*power
                print('HORNER',key,derivative,j,'TERMS',len(num),'SECONDS',round(time.time()-start,3),'RSS',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
            quotient,remainder=divmod(num,Q);assert num==quotient*Q+remainder
            print('GRAPH',key,'DERIVATIVE',derivative,'ZERO',not remainder,'TERMS',len(remainder),'SECONDS',round(time.time()-start,3),'RSS',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
            rec={'polynomial':key,'derivative':derivative,'B_degree':degree,'coefficients':[str(f) for f in fs],
                 'Qc_quotient':storepoly(key+'_d'+str(derivative)+'_quotient',quotient),
                 'graph_remainder':storepoly(key+'_d'+str(derivative)+'_remainder',remainder),'vanishes':not remainder}
            out['checks'].append(rec);save()
    print('DONE',round(time.time()-start,3),flush=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--worker',action='store_true');ap.add_argument('--rss-limit-kb',type=int,default=200000);args=ap.parse_args()
    if args.worker:worker();return
    start=time.time();child=subprocess.Popen([sys.executable,__file__,'--worker']);peak=0;last=0;deferred=False
    while child.poll() is None:
        try:
            for line in Path('/proc/'+str(child.pid)+'/status').read_text().splitlines():
                if line.startswith('VmRSS:'):peak=max(peak,int(line.split()[1]))
        except FileNotFoundError:pass
        if peak>args.rss_limit_kb:child.terminate();child.wait();deferred=True;break
        elapsed=time.time()-start
        if elapsed-last>15:
            (H/'runs/stage10_Qc_graph_progress.json').write_text(json.dumps({'elapsed':elapsed,'peak_child_rss_kb':peak})+'\n');last=elapsed
        time.sleep(.1)
    status={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'elapsed':time.time()-start,
            'peak_child_rss_kb':peak,'child_returncode':child.returncode,'resource_deferred':deferred}
    (H/'runs/stage10_Qc_graph_run.json').write_text(json.dumps(status,indent=2)+'\n');print('RUN',status,flush=True)
    if child.returncode or deferred:raise SystemExit(75)
if __name__=='__main__':main()
