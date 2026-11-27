# Last updated 2026-11-26 19:05 by X43
"""Line test: trace of the strict e-divisor at infinity vs (I + T^2 + TU):T at the corners."""
import argparse, os
from fractions import Fraction
from pathlib import Path
import sys
from qslib import msolve,singular
from inputs import digest

p=65521; w=(2,4,2,1)
locs={'utT':('1','V','R','Q'),'vtT':('Up','1','R','Q'),'rtT':('Up','Vp','1','Q')}
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('line',type=Path);ap.add_argument('scratch',type=Path)
    ap.add_argument('--time',type=int,default=380);ap.add_argument('--threads',type=int,default=2)
    args=ap.parse_args(); src=args.line; dest=args.scratch
    dest.mkdir(parents=True,exist_ok=True)
    inp=msolve.parse_input(src.read_text());assert inp.report.ok and inp.char==p
    V=list(inp.variables); I=[]
    assert set(V)=={'a2','a3','sig','n','m','zg','t'}
    for row in inp.polys:
        if any(e[V.index('n')] or e[V.index('zg')] for e in row): continue
        I.append({tuple(e[V.index(v)]*wi for v,wi in zip(['a2','a3','sig','m'],w))+(e[V.index('t')],):int(c) for e,c in row.items()})
    names=['a','b','s','m','t']; target=dest/'e_initial.ms'
    msolve.write_input(str(target),I,p,names)
    run=msolve.run_msolve(str(target),mode='g2',threads=args.threads,timeout=args.time,elim=4,elim_drl=0,linalg=2,log_path=str(target)+'.log')
    print('initial',digest(target),run.summary(),flush=True)
    if not run.answer.ok: return 3
    gb=[msolve.parse_polynomial(g,names) for g in run.answer.basis]
    if not any(any(sum(k[:4]) for k in d) for d in gb): print('Elimination-only output; full block basis required.');return 3
    tops=[]
    for d in gb:
        assert not any(e[i]%w[i] for e in d for i in range(4))
        D=max(sum(e[:4]) for e in d)
        tops.append({tuple(e[i]//w[i] for i in range(4))+(e[4],):c for e,c in d.items() if sum(e[:4])==D})
    for unit,img in locs.items():
        # M83's ordinary, unweighted g=6 input with the corner localization.
        archive=Path(os.environ.get('M83_SCRATCH','swarm/M83/scratch'))
        jsrc=archive/f't1cert_g6_65521_{unit}_k1.ms'
        J=msolve.parse_input(jsrc.read_text()); assert J.report.ok and J.char==p
        U={'utT':'U','vtT':'W','rtT':'Z'}[unit]
        ex={'T':1,U:1}
        assert any(len(d)==1 and d.get(tuple(ex.get(v,0) for v in J.variables))==1 for d in J.polys)
        an=msolve.read_answer(str(jsrc)+'.out','g2');assert an.ok
        eqs=[]
        for d in tops:
            parts=[]
            for e,c in d.items():
                parts.append(str(c)+''.join(f'*{v}^{i}' for v,i in zip((*img,'t'),e) if v!='1' and i))
            eqs.append('+'.join(parts))
        gs=','.join(an.basis)
        prog=f'ring r={p},({",".join(J.variables)}),dp; ideal G={gs};attrib(G,"isSB",1);ideal C={",".join(eqs)};ideal E=reduce(T*C,G);print("FAIL "+string(size(E)));'
        factors=["t-6","5*t-27","t-19300","t^2+32747*t+32790","t^2+56723*t+64151"]
        if unit!="rtT": factors+=["t-3"]
        for fac in factors:
            comp="*".join("("+z+")^"+("2" if z=="5*t-27" else "1") for z in factors if z!=fac)
            prog+=f'print("AT {fac} "+string(size(reduce(({comp})*T*C,G))));'
        r=singular.run(prog,timeout=120,max_rss_gb=1.0)
        print(unit,'J2',digest(jsrc),r.ok,r.reason,[l for l in r.output.splitlines() if l.startswith(('FAIL ','AT '))],flush=True)
        if not r.ok:return 3
    return 0
if __name__=='__main__':sys.exit(main())
