# Last updated 2026-11-26 18:37 by X43
"""Validate the characteristic-zero generic basis at p by two ideal containments and leading monomials."""
import sys
from pathlib import Path
from qslib import singular
from ebasis import field_rows
from inputs import digest
src,gb=map(Path,sys.argv[1:3]); p=65521
aff,rows=field_rows(src,p)
raw=gb.read_text().strip()
assert '/' not in raw, 'inspect non-polynomial coefficient denominators'
ref=[l[3:] for l in (Path(str(gb)+'.log')).read_text().splitlines() if l.startswith('LM ')]
code=f'''ring r=({p},h0,g0),({','.join(aff)}),dp;
option(redSB);
ideal J={','.join(rows)};
ideal G=std(J);
ideal H={raw};
print("N "+string(size(H))+" "+string(size(G)));
int i;
for(i=1;i<=size(H);i++){{print("LM "+string(leadmonom(H[i])));}}
print("RED1 "+string(size(reduce(H,G))==0));
attrib(H,"isSB",1);
print("RED2 "+string(size(reduce(G,H))==0));
print("LMAGREE "+string(size(reduce(lead(G),std(lead(H))))==0 && size(reduce(lead(H),std(lead(G))))==0));
'''
r=singular.run(code,timeout=840,max_rss_gb=2.55)
print('VALID',src.name,digest(src),gb.name,digest(gb),p,r.ok,r.reason,round(r.seconds,1),r.peak_rss_kb)
info=[z for z in r.output.splitlines() if z.startswith(('N ','RED','LMAGREE'))]
print('char0 LM preserved row for row',bool(ref) and ref==[l[3:] for l in r.output.splitlines() if l.startswith('LM ')],info)
if not (r.ok and ref and ref==[l[3:] for l in r.output.splitlines() if l.startswith('LM ')] and
        all(z in info for z in ('RED1 1','RED2 1','LMAGREE 1'))):
    print(r.output[-500:]);sys.exit(3)
