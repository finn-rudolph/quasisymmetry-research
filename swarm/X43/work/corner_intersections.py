# Last updated 2026-11-27 02:24 by X43
"""Residual base points where the order-two rtT test meets the cubic."""
from flint import nmod_poly,nmod_mpoly_ctx
from pathlib import Path
import sys

from inputs import digest
from qslib import msolve, singular

p=65521
F=nmod_poly([32790,32747,1],p)
t=nmod_poly([0,1],p)
s=t*pow(6,-1,p)
A=(3642*s**3-20026*s**2+s)%F
B=(6370*s-9555)%F
print('D2',F,F.factor()[1])
print('fibres A*g^2+B',A,B,'gcds',A.gcd(F),B.gcd(F))
print('g=6 check',((36*A+B)%F).gcd(F))
print('homogeneous intersections',[F(6),F(6*9*pow(10,-1,p)%p),F(3)])
C=nmod_mpoly_ctx.get(['t','g'],p)
t,g=C.gens(); e=2*t*t-27*t+59; w=t*pow(6,-1,p)
z=e.resultant((3642*w**3-20026*w**2+w)*g*g+6370*w-9555,'t')
print('parameter eliminant',z,z.factor()[1])

if len(sys.argv)>1:
    path=Path(sys.argv[1])
    src=msolve.parse_input(path.read_text()); assert src.report.ok and src.char==p
    ans=msolve.read_answer(str(path)+'.out','g2'); assert ans.ok
    variables=','.join(src.variables)
    code=f'ring s={p},({variables}),dp;ideal G={",".join(ans.basis)};attrib(G,"isSB",1);'
    code+='ideal C=quotient(G,ideal(T^2))+ideal(72*h0^2-162*h0*g0+59*g0^2);'
    code+='ideal B=std(C);print("BAD_DIM "+string(dim(B)));print("BAD_LENGTH "+string(vdim(B)));'
    code+='ideal E=std(C+ideal(643*g0*Up-288*h0+41*g0,413449*g0^2*Vp-261792*h0+752928*g0,Q));'
    code+='print("GRAPH_BAD_DIM "+string(dim(E)));print("GRAPH_BAD_LENGTH "+string(vdim(E)));'
    r=singular.run(code,timeout=80,max_rss_gb=2.3)
    print('SQUARE',digest(path),r.ok,r.reason,
          [s for s in r.output.splitlines() if s.startswith(('BAD_','GRAPH_BAD_'))],flush=True)
    if not r.ok:sys.exit(3)
