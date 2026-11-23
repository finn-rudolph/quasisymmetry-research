# Last updated 2026-11-22 18:21 by X41 (Codex)
"""Higher precision lift and bounded rational-coordinate probe, no GB."""
import json,math,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from hensel37_control import ev,solve
from schur import parse_generic
H=Path(__file__).resolve().parent

def reconstruct(a,m,bound):
    r0,r1=m,a%m;t0,t1=0,1
    while r1 and abs(r1)>bound:
        q=r0//r1;r0,r1=r1,r0-q*r1;t0,t1=t1,t0-q*t1
    if not t1:return None
    if t1<0:r1,t1=-r1,-t1
    if abs(r1)<=bound and t1<=bound and math.gcd(r1,t1)==1 and (a*t1-r1)%m==0:
        return Fraction(r1,t1)
    return None

start=time.time();seed=json.loads((H/'runs'/'hensel37_control.json').read_text())['records'][-1]
cp=json.loads((H/'runs'/'candidate_presentation.json').read_text())
quad=json.loads((H/'runs'/'quadratic_elimination.json').read_text())
names=cp['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
parse=lambda s:parse_generic(s,ctx,names)
terms=lambda f:[(tuple(map(int,m)),Fraction(str(c))) for m,c in f.to_dict().items()]
polys=[parse(quad[k]) for k in ['F','G']]+[parse(next(r['poly'] for r in cp['residual'] if r['label']==lab)) for lab in ['D[0,0,7]','D[6,0,1]']]
indices=[names.index(n) for n in ['a2v','a3v','h0','g0']]
ft=[terms(f) for f in polys];jt=[[terms(f.derivative(j)) for j in indices] for f in polys]
point=[seed['point'][n] for n in names];exponent=seed['exponent'];history=[]
for target in [16,32,64]:
    modulus=37**target;oldmod=37**exponent
    residuals=[ev(f,point,modulus) for f in ft];assert all(v%oldmod==0 for v in residuals)
    delta=solve([[ev(f,point,modulus) for f in row] for row in jt],residuals,modulus)
    assert all(x%oldmod==0 for x in delta)
    for j,d in zip(indices,delta):point[j]=(point[j]-d)%modulus
    assert all(ev(f,point,modulus)==0 for f in ft)
    history.append({'exponent':target,'four_residuals':[0]*4,'point':{n:point[names.index(n)] for n in ['h0','g0','a2v','a3v']}})
    exponent=target
    print('LIFT',target,'verified','seconds',round(time.time()-start,3),flush=True)
bound=10**6;assert modulus>2*bound**2
assert reconstruct(12345*pow(67891,-1,modulus)%modulus,modulus,bound)==Fraction(12345,67891)
h,g,a,b=[point[names.index(n)] for n in ['h0','g0','a2v','a3v']];hinv=pow(h,-1,modulus)
coordinates={'h':h,'g':g,'a2':a,'a3':b,'r':g*hinv%modulus,'z':hinv**2%modulus,
             'A':a*pow(hinv,3,modulus)%modulus,'B':b*pow(hinv,5,modulus)%modulus,
             'h_squared':h*h%modulus,'g_squared':g*g%modulus,'h_times_g':h*g%modulus}
reconstructed={n:reconstruct(v,modulus,bound) for n,v in coordinates.items()}
print('BOUNDED_RATIONAL_COORDINATES',{n:str(v) if v is not None else None for n,v in reconstructed.items()},flush=True)
exact_solution=False
if all(reconstructed[n] is not None for n in ['h','g','a2','a3']):
    pp=[Fraction(0)]*len(names)
    for n,key in [('h0','h'),('g0','g'),('a2v','a2'),('a3v','a3')]:pp[names.index(n)]=reconstructed[key]
    vals=[sum((co*math.prod(pp[j]**e for j,e in enumerate(m)) for m,co in f),Fraction(0)) for f in ft]
    exact_solution=not any(vals);print('EXACT_Q_EQUATION_CHECK',exact_solution,flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'history':history,'modulus':modulus,'height_bound':bound,
     'coordinate_residues':coordinates,'rational_reconstructions':{n:str(v) if v is not None else None for n,v in reconstructed.items()},
     'exact_Q_solution_found':exact_solution,
     'scope':'Bounded rational-coordinate test for the known Hensel branch. No small rational coordinate does not imply absence of an algebraic resonance; exact Hensel existence already proved.'}
(H/'runs'/'hensel_rational_probe.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
