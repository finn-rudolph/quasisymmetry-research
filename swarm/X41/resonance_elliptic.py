# Last updated 2026-11-22 20:30 by X41 (Codex)
"""Exact genus-one chart of the constructed stage9 cubic; polynomial arithmetic."""
import hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent
start=time.monotonic();stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
source=HERE/'runs/quadratic_elimination.json';data=json.loads(source.read_text())
names=['h0','g0','a2v','a3v'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
h,g,X,Y=ctx.gens();F=parse(data['F'],ctx,names);G=parse(data['G'],ctx,names)
def coefficient(f,index,power):
    return ctx.from_dict({tuple(0 if k==index else e for k,e in enumerate(m)):c
                          for m,c in f.to_dict().items() if m[index]==power})
c=coefficient(F,3,2);b=coefficient(F,3,1);f=coefficient(F,3,0)
assert F==c*Y**2+b*Y+f and c==-4608*(6*h+g)
D=b*b-4*c*f;assert D.degrees()[2]==4 and D.degrees()[3]==0
coeff=[coefficient(D,2,k) for k in range(5)];e,d,cc,bb,a=coeff
assert a==24576**2
I=12*a*e-3*bb*d+cc**2
J=72*a*cc*e+9*bb*cc*d-27*a*d**2-27*bb**2*e-2*cc**3
disc=(4*I**3-J**2)/27
# Cross-check the invariant formula by the defining resultant.
res=D.resultant(D.derivative(2),2)
assert res==a*disc
slice_values={n:str(poly.subs({0:1,1:6})) for n,poly in [('I',I),('J',J),('discriminant',disc)]}
assert disc.subs({0:1,1:6})!=0
alpha=49152*h**2-88576*h*g+30464*g**2-16384
f3=ctx.from_dict({m:co for m,co in F.to_dict().items() if m[2]+m[3]==3})
g4=ctx.from_dict({m:co for m,co in G.to_dict().items() if m[2]+m[3]==4})
assert f3==X**2*(alpha*X-24576*Y)
assert g4==614400*g**2*X**4
out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'names':names,'quadratic_coefficient':str(c),'linear_coefficient':str(b),'constant_coefficient':str(f),
 'quartic_D':str(D),'quartic_coefficients_ascending':[str(q) for q in coeff],
 'binary_quartic_I':str(I),'binary_quartic_J':str(J),'quartic_discriminant':str(disc),
 'resultant_identity':'Res_X(D,D_X)=24576^2*discriminant, verified exactly',
 'specialization_1_6':slice_values,'F_top':str(f3),'G_top':str(g4),
 'scope':'Constructed stage9 cubic, smooth genus1 on (6h+g)*discriminant!=0. This does not prove full original Sigma9/10 necessity.',
 'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
dest=HERE/'runs/resonance_elliptic.json';dest.write_text(json.dumps(out,indent=2)+'\n');assert dest.stat().st_size<2000000
print('QUARTIC',len(D),'DISCRIMINANT',len(disc),'DEGREES',disc.degrees(),'NONZERO_AT_1_6',True,flush=True)
print('COMPLETE','seconds',round(out['seconds'],3),'rss_kb',out['peak_rss_kb'],'bytes',dest.stat().st_size,flush=True)
