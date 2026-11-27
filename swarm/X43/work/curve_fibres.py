# Last updated 2026-11-27 00:18 by X43
"""Thin native e fibres over the function fields of the low-degree base curves."""
import sys
from pathlib import Path

from flint import nmod_mpoly, nmod_mpoly_ctx
from qslib import msolve, singular
from inputs import digest

root=Path(sys.argv[1])
for unit in (sys.argv[2:] or ['Bs','Bn']):
    src=root/('q/Bs_bd_g1.ms' if unit=='Bs' else 'bnnew.ms')
    pi=msolve.parse_input(src.read_text()); assert pi.report.ok
    V=list(pi.variables)
    p=65521
    rows=[]
    for row in pi.polys:
        if unit=='Bs' and any(e[V.index('zg')] for e in row):
            continue
        poly='+'.join(str(c%p)+''.join(f'*{v}^{k}' for v,k in zip(V,e) if k)
                      for e,c in row.items() if c%p and (unit=='Bn' or not e[V.index('n')]))
        if poly: rows.append(poly)
    if unit=='Bs':
        recipe=[
            ('g=h','g0-h0'),
            ('g=2h','g0-2*h0'),
            ('9g=10h','9*g0-10*h0'),
            ('quadratic','12217*h0^2-11108*h0*g0+g0^2'),
            ('cubic','3642*h0^3-20026*h0^2*g0+h0*g0^2+6370*h0-9555*g0'),
        ]
        var='a2,a3,sig,m,g0'
    else:
        recipe=[('new Bn','0')]
        var='a2,a3,sig,zg,g0'
    for label,f in recipe:
        code=f'ring R=({p},h0),({var}),dp;ideal J={",".join(rows)},{f};option(redSB);ideal G=std(J);'
        code+='print("DIM "+string(dim(G)));print("LENGTH "+string(vdim(G)));'
        if unit=='Bn':
            code+='ring S=('+str(p)+',h0),('+var+'),lp;option(redSB);ideal H=std(imap(R,G));'
            code+='for(int i=1;i<=size(H);i++){print("LM "+string(leadmonom(H[i])));print("LC "+string(leadcoef(H[i])));}'
            code+='print("ELIM "+string(H[1])); print("POLY_BASIS "+string(H));'
        r=singular.run(code,timeout=120,max_rss_gb=2)
        print(unit,label,digest(src),r.ok,r.reason,round(r.seconds,2),
              [z for z in r.output.splitlines() if z.startswith(('DIM','LENGTH','LM'))],flush=True)
        if not r.ok:
            print(r.output[-320:])
            sys.exit(3)
        if unit=='Bn':
            R=nmod_mpoly_ctx.get(['h0','g0'],p)
            linear=[nmod_mpoly(z[3:],ctx=R) for z in r.output.splitlines() if z.startswith('LC ')]
            eliminants=[nmod_mpoly(z[5:],ctx=R) for z in r.output.splitlines() if z.startswith('ELIM ')]
            assert len(linear)==5 and len(eliminants)==1
            basis=next(z[11:] for z in r.output.splitlines() if z.startswith('POLY_BASIS '))
            assert '/' not in basis
            print('ELIM deg g',eliminants[0].degrees()[1])
            for left,right in [(2163,6)]:
                print('SAMPLE',left,right,'lc', [int(d(left,right)) for d in linear],
                      'eliminant',int(eliminants[0](left,right)))
