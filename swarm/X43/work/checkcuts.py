# Last updated 2026-11-26 18:40 by X43
"""Check the projection certificates on independently substituted native exact g=6 rows, in Singular."""
from pathlib import Path
from qslib import singular,msolve
import sys
from inputs import digest
line,directory=map(Path,sys.argv[1:3])
pi=msolve.parse_input(line.read_text())
assert pi.report.ok and list(pi.variables)==['h0','a2v','a3v','s1v','nr2','nr3','zt']
p=65521; wt=(2,4,1,1,2)
tops=[]
for d in pi.polys[:-1]:
    deg=max(sum(i*w for i,w in zip(e[1:6],wt)) for e in d)
    fs=[]
    for e,c in d.items():
        if sum(i*w for i,w in zip(e[1:6],wt)) != deg: continue
        co=c.numerator*pow(c.denominator,-1,p)%p
        fs.append(str(co)+''.join('*%s^%d'%(v,i) for v,i in zip(['t','a','b','s','n','m'],e) if i))
    tops.append('+'.join(fs))
prod='*'.join('('+s+')' for i in range(3)
              for s in msolve.read_answer(str(directory/f'cut5_{i}.ms.out'),'g2').basis
              if set('asz').isdisjoint(s))  # t-only monomials, with numeric coefficients
assert prod
print('Native exact line',digest(line),'first section bound',prod,flush=True)
for j in [5,11]:
    for i in range(3):
        a,s,n=('a' if i<2 else '1'),('s','1','0')[i],('1','0','0')[i]
        m=f'{j}*{a}+{j+2}*{s}^2+{j+3}*{s}*{n}+{2*j+3}*{n}^2'
        b=f'{j+1}*{a}^2+{2*j+1}*{a}*{s}^2+{j-2}*{s}^4+{j+5}*{s}*{n}^3+{j}*{n}^4'
        code=f'ring r0={p},(t,a,b,s,n,m),dp; ideal Q={",".join(tops)}; ring r={p},(s,a,z,t),dp; map M=r0,t,{a},{b},{s},{n},{m}; ideal I=M(Q),z*t*(8*t+6)*(t-3)-1;'
        if j==11: code+=f'I=I,({prod});'
        f=prod if j==5 else '1'
        code+=f'ideal G=std(I); print("TEST "+string(reduce({f},G)==0));'
        r=singular.run(code,timeout=120,max_rss_gb=1.35)
        print('SINGULAR',j,i,'ok',r.ok,r.reason,round(r.seconds,2),'TEST 1' in r.output.splitlines(),flush=True)
        if not r.ok or 'TEST 1' not in r.output.splitlines(): print(r.output[-400:]);sys.exit(3)
