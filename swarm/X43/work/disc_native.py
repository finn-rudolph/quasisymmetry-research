# Last updated 2026-11-27 00:16 by X43
"""Compare native geometric fibres to scalar projection in selected discriminant classes."""
import sys
from pathlib import Path
from qslib import singular
from ebasis import field_rows
from inputs import digest

src=Path(sys.argv[1]); p=65521
aff,rows=field_rows(src,p)
assert aff==['a2','a3','sig','m']
print('INPUT',digest(src),flush=True)
for t in [65521-1841,65521-47288,65521-56387,3,6,13,'quadratic']:
    main=f'ring s={p},(h0,g0,a2,a3,sig,m),dp;ideal J={",".join(rows)};'
    if t=='quadratic':
        main+=f'ring r=({p},t),(a2,a3,sig,m),dp;minpoly=t^2+32747*t+32790;map ev=s,t,6,a2,a3,sig,m;'
    else:
        main+=f'ring r={p},(a2,a3,sig,m),dp;map ev=s,{t},6,a2,a3,sig,m;'
    main+='ideal I=ev(J);option(redSB);ideal G=std(I);'
    main+='print("DIM "+string(dim(G)));print("LENGTH "+string(vdim(G)));'
    main+='proc powerMod(poly a, int k, ideal G){poly b=1;while(k>0){if(k%2==1){b=reduce(b*a,G);} a=reduce(a*a,G);k=k div 2;}return(b);}'
    main+='if(dim(G)==0){ideal K=kbase(G);ideal Fr; for(int i=1;i<=size(K);i++){Fr[i]=powerMod(K[i],'+str(p)+',G);} matrix M=coeffs(Fr,K,a2*a3*sig*m); print("REDUCED "+string(rank(M)));}'
    r=singular.run(main,timeout=90)
    print('H',t,r.ok,r.reason,[v for v in r.output.splitlines() if v.startswith(('DIM','LENGTH','REDUCED'))],flush=True)
    if not r.ok or 'REDUCED' not in r.output:
        print(r.output[-340:])
        sys.exit(3)
