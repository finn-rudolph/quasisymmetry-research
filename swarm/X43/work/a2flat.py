# Last updated 2026-11-26 18:45 by X43
"""Order-one a2vwt special fibre vs Q with t a ring variable, exact family G'' test."""
from pathlib import Path
from fractions import Fraction
import sys
from qslib import msolve,singular
from inputs import digest
src=Path(sys.argv[1]); dest=Path(sys.argv[2]); timeout=int(sys.argv[3])
pi=msolve.parse_input(src.read_text()); assert pi.report.ok and pi.char==0
w=(2,4,1,1,2); names=['t','b','s','n','m']
rows=[]
for f in pi.polys[:-1]:
    deg=max(sum(x*i for x,i in zip(e[1:6],w)) for e in f)
    rows.append('+'.join(f'({c})'+''.join('*%s^%d'%(v,i) for v,i in zip(names,(e[0],*e[2:6])) if i)
                         for e,c in f.items() if sum(x*i for x,i in zip(e[1:6],w))==deg))
def ring(p):
    return f'ring r={p},(b,s,n,m,z,t),(dp(5),dp(1)); option(redSB); ideal J={",".join(rows)},z*t*(8*t+6)-1;'
qfile=dest/'a2flatQ.sing'
if not qfile.exists():
    r=singular.run(ring(0)+f'ideal G=std(J);print("N "+string(size(G)));print("RED "+string(size(reduce(J,G))==0));write(":w {qfile}",string(G));',timeout=timeout,max_rss_gb=2.5)
    print('Q',digest(src),r.ok,r.reason,round(r.seconds,2),r.peak_rss_kb,[s for s in r.output.splitlines() if s.startswith(('N ','RED '))],flush=True)
    if not r.ok or 'RED 1' not in r.output.splitlines():sys.exit(3)
raw=qfile.read_text().strip()
# G coefficients may be rational: clear each row's scalar content before testing reduction.
V=['b','s','n','m','z','t']
import re
from math import lcm,gcd
# Singular short variable names use compact monomial syntax. Clear denominators/content inside Singular by
# operating on each basis element over Q; use two maps in one program for reduction and leading monomial comparison.
code=ring(0)+f'ideal H={raw}; int i; for(i=1;i<=size(H);i++){{H[i]=cleardenom(H[i]);}} ideal ML=leadmonom(H);\n'
code+='ring rp=65521,(b,s,n,m,z,t),(dp(5),dp(1));option(redSB);ideal B=imap(r,H); ideal J=imap(r,J); ideal G=std(J); ideal L=imap(r,ML);int i;int ok=1;for(i=1;i<=size(L);i++){if(leadmonom(B[i])!=L[i]){ok=0;}} print("KEEP "+string(ok));print("RED1 "+string(size(reduce(B,G))==0));attrib(B,"isSB",1);print("RED2 "+string(size(reduce(G,B))==0));print("LM "+string(size(reduce(lead(G),std(L)))==0 && size(reduce(L,std(lead(G))))==0));'
r=singular.run(code,timeout=timeout,max_rss_gb=2.5)
print('MOD',digest(qfile),r.ok,r.reason,round(r.seconds,1),r.peak_rss_kb,r.output[-380:],flush=True)
if not r.ok or not all(z in r.output.splitlines() for z in ('KEEP 1','RED1 1','RED2 1','LM 1')):sys.exit(3)
