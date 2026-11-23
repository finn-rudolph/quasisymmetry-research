# Last updated 2026-11-22 23:57 by X41 (Codex), structural assistant
"""Exact R/S double-graph tests on the known Qc background; polynomial only."""
import gzip,json,time,hashlib,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time()
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
d=load('scaled_offset_T_Qcurve.json.gz');t=load('stage10_T_parameter.json.gz')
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
def coefficients(text):
    f=parse(text,cc,t['names']);assert f.degrees()[0]==0
    return [c.from_dict({m[2:]:a for m,a in f.to_dict().items() if m[1]==j}) for j in range(int(f.degrees()[1])+1)]
def save():
    packed=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(packed)<1900000
    (H/'runs/stage10_Qc_graph.json.gz').write_bytes(packed)
for key in ['R','S','J','L']:
    original=coefficients(t['substitutions'][key]['primitive'])
    for derivative in [0,1]:
        fs=original if derivative==0 else [(j+1)*original[j+1] for j in range(len(original)-1)]
        degree=len(fs)-1;num=fs[-1]%Q;power=c.constant(1);trace=[]
        for j in range(degree-1,-1,-1):
            power=(power*den)%Q
            raw=num*(-D)+fs[j]*power;quot,rem=divmod(raw,Q);assert raw==quot*Q+rem
            trace.append({'j':j,'denominator_power_remainder':str(power),'numerator_before':str(num),'quotient':str(quot),'remainder':str(rem)})
            num=rem
        rec={'polynomial':key,'derivative':derivative,'B_degree':degree,'coefficients':[str(f) for f in fs],
             'trace':trace,'graph_remainder':str(num),'vanishes':not num}
        out['checks'].append(rec);save()
        print('GRAPH',key,'DERIVATIVE',derivative,'ZERO',not num,'TERMS',len(num),'SECONDS',round(time.time()-start,3),'RSS',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('resource boundary; partial exact results retained')
print('DONE',round(time.time()-start,3),flush=True)
