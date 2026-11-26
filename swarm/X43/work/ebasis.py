# Last updated 2026-11-26 18:28 by X43
"""Generic e-boundary in four variables. Write cleared standard basis into scratch for specialization."""
import argparse
import sys
from pathlib import Path
from qslib import msolve, singular
from inputs import digest

def field_rows(path, p):
    data = msolve.parse_input(path.read_text())
    assert data.report.ok and data.char in (0,p)
    V = list(data.variables)
    aff = [v for v in V if v not in ('zg','h0','g0','n')]
    rows = []
    for d in data.polys:
        if any(e[V.index('zg')] for e in d):
            continue
        pieces = []
        for ex,c in d.items():
            if ex[V.index('n')]:
                continue
            if p:
                c = int(c) % p
            if c:
                pieces.append('*'.join([str(c)] + [f'{v}^{i}' for v,i in zip(V,ex) if i]))
        if pieces:
            rows.append('+'.join(pieces).replace('+-','-'))
    return aff,rows

if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('input',type=Path); ap.add_argument('p',type=int)
    ap.add_argument('--timeout',type=int,default=840); ap.add_argument('--memory',type=float,default=2.6)
    a=ap.parse_args(); aff,J=field_rows(a.input,a.p)
    dest=a.input.parent/(a.input.stem+f'_std_{a.p}.sing')
    code=f'''ring r=({a.p},h0,g0),({','.join(aff)}),dp;
option(redSB);
ideal J={','.join(J)};
ideal G=std(J);
print("VDIM "+string(vdim(G)));
print("NGB "+string(size(G)));
print("CHECK_INPUT "+string(size(reduce(J,G))==0));
ideal H=G; attrib(H,"isSB",0);
ideal Hcheck=std(H);
print("CHECK_LM "+string(size(reduce(lead(Hcheck),std(lead(G))))==0 && size(reduce(lead(G),std(lead(Hcheck))))==0));
int i;
for(i=1;i<=size(G);i++){{print("LM "+string(leadmonom(G[i])));}}
write(":w {dest}",string(G));
'''
    r=singular.run(code,timeout=a.timeout,max_rss_gb=a.memory,log_path=str(dest)+'.log')
    print('EBASIS',a.input.name,digest(a.input),a.p,'ok',r.ok,r.reason,'sec',round(r.seconds,1),'rss',r.peak_rss_kb)
    lines=[x for x in r.output.splitlines() if x.startswith(('VDIM ','CHECK_','NGB ','LM '))]
    print('\n'.join(lines))
    if not (r.ok and 'CHECK_INPUT 1' in lines and 'CHECK_LM 1' in lines and dest.exists()):
        print(r.output[-500:]); sys.exit(3)
    print('BASIS',dest.name,digest(dest))
