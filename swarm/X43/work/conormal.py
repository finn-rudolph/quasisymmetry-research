# Last updated 2026-11-27 00:17 by X43
"""Test absolute conormal rank on selected native e-boundary fibres."""
import sys
from pathlib import Path

from qslib import msolve, singular
from inputs import digest

src=Path(sys.argv[1]); p=65521
data=msolve.parse_input(src.read_text()); assert data.report.ok and data.char==p
variables=list(data.variables)
aff=variables[:4]
assert aff in (['a2','a3','sig','m'],['a2','a3','sig','mp'])
names=aff+['n','h0','g0']
assert set(variables)==set(names+['zg'])
polys=[]
for row in data.polys:
    if any(e[variables.index('zg')] for e in row):
        continue
    if all(e[variables.index('n')]>=2 for e in row):
        continue
    polys.append('+'.join(str(c)+''.join(f'*{v}^{e[variables.index(v)]}' for v in names if e[variables.index(v)])
                          for e,c in row.items()))
print('INPUT',digest(src),len(polys),flush=True)
points=[arg if arg in ('generic','quadratic') else int(arg) for arg in sys.argv[2:]]
for h in points:
    g=6
    fields=','.join(aff)
    main=f'ring s={p},({",".join(names)}),dp; ideal J={",".join(polys)};matrix A=jacob(J);'
    if h=='generic':
        assert aff[-1]=='mp'
        main+=f'ring r=({p},h0),({fields},g0,zg),dp; map ev=s,{fields},0,h0,g0;'
    elif h=='quadratic':
        main+=f'ring r=({p},t),({fields}),dp;minpoly=t^2+32747*t+32790;map ev=s,{fields},0,t,6;'
    else:
        main+=f'ring r={p},({fields}),dp; map ev=s,{fields},0,{h},{g};'
    main+='ideal Q=ev(J);matrix A=ev(A);'
    if aff[-1]=='mp':
        main+='Q=Q+ideal(mp);'
    if h=='generic':
        main+='Q=Q+ideal(zg*h0*g0*(8*h0+g0)-1);'
    main+='option(redSB);ideal G=std(Q);print("DIM "+string(dim(G)));print("LENGTH "+string(vdim(G)));'
    main+='matrix R[nrows(A)][7];for(int i=1;i<=nrows(A);i++){for(int j=1;j<=ncols(A);j++){R[i,j]=reduce(A[i,j],G);}}'
    main+='ideal C=G; int done=0; int examined=0;'
    thin_cols=[1,2,3,4,6,7]
    for equation_count in [4,5]:
        main+='C=G;done=0;examined=0;'
        columns=thin_cols if equation_count==4 else list(range(1,8))
        # A small initial subset often suffices. Increase the number of rows only if its minors vanish.
        main+=f'for(int endRow={equation_count+1};endRow<=nrows(A);endRow=endRow+3){{'
        main+=f'if(done==0){{matrix M[endRow][{len(columns)}]; for(int i=1;i<=endRow;i++){{'
        for j,c in enumerate(columns,1):
            main+=f'M[i,{j}]=R[i,{c}];'
        main+=f'}} ideal E=reduce(minor(M,{equation_count}),G);C=std(C+E);examined=endRow;if(reduce(1,C)==0){{done=1;}}}}'
        main+='}'
        main+=f'print("RANK {equation_count} "+string(done)+" rows "+string(examined));'
    r=singular.run(main,timeout=100,max_rss_gb=2.1)
    print('H',h,r.ok,r.reason,[v for v in r.output.splitlines() if v.startswith(('DIM','LENGTH','RANK'))],flush=True)
    if not r.ok:
        print(r.output[-550:])
        sys.exit(3)
