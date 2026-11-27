# Last updated 2026-11-27 00:10 by X43
"""Locate the support of T in the square-boundary quotient in the three charts."""
import sys
from pathlib import Path
from flint import nmod_mpoly, nmod_mpoly_ctx
from qslib import msolve, singular
from inputs import digest

source, mode=map(str,sys.argv[1:3])
if mode=='Bn':
    a=Path(source)
    print('Bn relative tangent input',digest(a))
    C=nmod_mpoly_ctx.get(['h0','g0'],65521)
    rows=[nmod_mpoly(x,ctx=C) for x in a.read_text().splitlines()]
    d=rows[0]
    for v in rows[1:]:
        d=d.gcd(v)
    print('Bn common gcd',d)
    code='ring r=65521,(h0,g0),dp; ideal I='+','.join(str(f) for f in rows)+';'
    code+='ideal G=std(I); print("DIM "+string(dim(G)));print("LENGTH "+string(vdim(G)));'
    code+='proc powerMod(poly a,int k,ideal G){poly b=1;while(k>0){if(k%2){b=reduce(a*b,G);}a=reduce(a*a,G);k=k div 2;}return(b);}'
    code+='ideal K=kbase(G);ideal Fr;for(int i=1;i<=size(K);i++){Fr[i]=powerMod(K[i],65521,G);}print("REDUCED "+string(rank(coeffs(Fr,K,h0*g0))));'
    test=singular.run(code,timeout=90)
    assert test.ok,test.reason
    print('\n'.join(x for x in test.output.splitlines() if x.startswith(('DIM','LENGTH','REDUCED'))))
    sys.exit(0)

a=Path(source)
pi=msolve.parse_input(a.read_text()); assert pi.report.ok
run=msolve.run_msolve(str(a),threads=2,timeout=120,mode='g2',linalg=2)
print(mode,digest(a),run.summary(),flush=True)
assert run.answer.ok
names=list(pi.variables)
boundary, first, second={'utT':('U','V','R'),'vtT':('W','Up','R'),'rtT':('Z','Up','Vp')}[mode]
extra=next(v for v in names if v not in ('T',boundary,first,second,'zg','h0','g0'))
code=f'ring r={pi.char},({",".join(names)}),dp; ideal G={",".join(run.answer.basis)};attrib(G,"isSB",1);'
code+=f'ideal B=quotient(G,ideal(T))+ideal(T,{boundary});option(redSB); B=std(B);'
code+='int i;int j;list L;ideal C;'
nonpar='*'.join(v for v in names if v not in ['h0','g0'])
for label,constraint in [('B','0'),('FIRST',first),('SECOND',second),('LAST',extra),('BOTH',first+','+second),('SLOPE','g0-2*h0'),('SLOPE_NO_M','g0-2*h0,'+extra)]:
    code+=f'print("TEST {label}"); ideal Bc=std(B+ideal({constraint})); C=std(eliminate(Bc,{nonpar}));print("DIM "+string(dim(Bc))+" "+string(dim(C)));'
    code+='for(i=1;i<=size(C);i++){L=factorize(C[i]);for(j=1;j<=size(L[1]);j++){print("FAC "+string(L[1][j])+" "+string(L[2][j]));}}'
    if label in ('B','SLOPE'):
        code+=f'ideal D=std(eliminate(Bc,{"zg*T*"+boundary})); print("BASIS "+string(D));'
r=singular.run(code,timeout=140,max_rss_gb=2.5)
assert r.ok,r.reason
for line in r.output.splitlines():
    if line.startswith(('TEST','FAC','DIM')):
        print(line)
    if line.startswith('BASIS '):
        d=line[6:]
        print('BASIS',d if len(d)<900 else d[:500]+' ... '+str(len(d)),flush=True)
