# Last updated 2026-11-22 21:34 by X41 (Codex)
"""Numerical continuation seeds from the already studied stage10 fibres.

Discovery only: no absence, count, completeness, or exact root assertion.
"""
import hashlib,json,resource,subprocess,time,warnings
from pathlib import Path
import numpy as np
from scipy.optimize import root
from flint import fmpq
from affine_reduce import parse
from flint import fmpq_mpoly_ctx,Ordering
from nonic_motion import spec
from shape_check import parsed
HERE=Path(__file__).resolve().parent
start=time.monotonic();source=HERE/'runs/scaled_conditional.json'
d=json.loads(source.read_text());ctx=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
polys=[parse(d['rows'][i]['poly'],ctx,d['names']).to_dict() for i in (0,1,6,12)]
arrays=[(np.array(list(f),dtype=int),np.array([float(c) for c in f.values()])) for f in polys]
derivatives=[]
for f in polys:
    derivatives.append([])
    for j in range(4):
        q={tuple(e-int(k==j) for k,e in enumerate(m)):c*m[j] for m,c in f.items() if m[j]}
        derivatives[-1].append((np.array(list(q),dtype=int),np.array([float(c) for c in q.values()])))
def evaluate(pair,x):
    ex,co=pair
    return float(np.dot(co,np.prod(np.power(x,ex),axis=1)))
def values(x):return np.array([evaluate(a,x) for a in arrays])
def jacobian(x):return np.array([[evaluate(a,x) for a in row] for row in derivatives])
data=json.loads((HERE/'runs/quadratic_elimination.json').read_text())
P,U,V=[parsed(data[k]) for k in ('P','U','V')]
pairs=json.loads((HERE/'runs/nonic_motion.json').read_text())['rows']
seeds=[]
for pair in pairs:
    h,g=fmpq(pair['h']),fmpq(pair['g'])
    if not h:continue
    pp,uu,vv=[spec(q,h,g) for q in (P,U,V)]
    roots=np.polynomial.polynomial.polyroots(np.array(list(map(float,pp.coeffs()))))
    for a in roots:
        if abs(a.imag)>1e-6*max(1,abs(a.real)):continue
        a=float(a.real)
        b=-np.polynomial.polynomial.polyval(a,list(map(float,vv.coeffs())))/np.polynomial.polynomial.polyval(a,list(map(float,uu.coeffs())))
        seeds.append([a/float(h)**3,b/float(h)**5,float(g/h),float(1/h**2)])
solutions=[];attempts=[]
warnings.filterwarnings('ignore',category=RuntimeWarning)
for index,seed in enumerate(seeds):
    x0=np.array(seed);scale=np.maximum(1,abs(x0));rowscale=np.maximum(1,np.sum(abs(jacobian(x0))*scale,axis=1))
    fn=lambda y:values(y*scale)/rowscale
    jn=lambda y:jacobian(y*scale)*scale/rowscale[:,None]
    sol=root(fn,x0/scale,jac=jn,method='hybr',options={'maxfev':800,'xtol':1e-10})
    x=sol.x*scale
    terms=np.array([np.dot(abs(co),np.prod(np.power(abs(x),ex),axis=1)) for ex,co in arrays])
    residual=float(np.max(abs(values(x))/np.maximum(1,terms)))
    good=bool(sol.success and residual<1e-12 and x[3]>1e-8 and abs(x[2])>1e-6 and np.max(abs(x))<1e9)
    attempts.append({'seed':seed,'success':bool(sol.success),'relative_residual':residual,'candidate':good,'nfev':int(sol.nfev)})
    if good and not any(np.max(abs(x-np.array(q['A_B_r_z']))/np.maximum(1,abs(x)))<1e-5 for q in solutions):
        h=1/np.sqrt(x[3]);g=x[2]*h
        row={'A_B_r_z':x.tolist(),'a2_a3_h_g':[float(x[0]*h**3),float(x[1]*h**5),float(h),float(g)],
             'relative_residual':residual,'elliptic':bool(x[2]*(x[2]-4)>0),'seed_index':index}
        solutions.append(row);print('NUMERICAL_CANDIDATE',row,flush=True)
    if index%10==0:print('PROGRESS',index,len(seeds),'candidates',len(solutions),'seconds',round(time.monotonic()-start,2),flush=True)
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_rows':[0,1,6,12],
     'solutions':solutions,'attempts':attempts,'seconds':time.monotonic()-start,
     'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     'scope':'Float64 discovery candidates only, from previously studied stage10 fibres. No absence or completeness assertion; exact interval certification remains necessary.'}
(HERE/'runs/real_gamma_probe.json').write_text(json.dumps(out,indent=2)+'\n')
print('COMPLETE',len(seeds),'seeds',len(solutions),'candidates','seconds',round(out['seconds'],2),'rss',out['peak_rss_kb'],flush=True)
