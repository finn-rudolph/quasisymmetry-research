# Last updated 2026-11-27 00:16 by X43
"""Test torsion over exceptional line classes by the length of a projective special fibre."""
import json, os, sys
from pathlib import Path
from flint import nmod_poly
from qslib import msolve,singular
from inputs import digest

p=65521; unit=sys.argv[1]; dest=Path(sys.argv[2]); dest.mkdir(exist_ok=True,parents=True)
archive=Path(os.environ.get('M83_SCRATCH','swarm/M83/scratch'))
src=archive/f'tfam_g6_65521_{unit}_k1.ms'
pi=msolve.parse_input(src.read_text());assert pi.report.ok
V=list(pi.variables); names=['a','b','s','m','t']; w=(2,4,2,1)
aff=['a2','a3','sig','m' if unit=='Bs' else 'mp']; pol=[]
for d in pi.polys:
    if any(e[V.index('zg')] or e[V.index('n')] for e in d): continue
    pol.append({tuple(e[V.index(x)]*k for x,k in zip(aff,w))+(e[V.index('t')],):c for e,c in d.items()})
native='--native' in sys.argv[3:]
if native:
    path=Path(str(src)+'.out')
    assert f'eliminating first {len(V)-1} variables, blocks: graded reverse lexicograph' in path.open().read(350)
    answer=msolve.read_answer(str(path),'g2')
    assert answer.ok and V[-1]=='t'
    names=V
    print(unit,'prior native full block basis',digest(src),digest(path),len(answer.basis),flush=True)
else:
    fpath=dest/f'proj_{unit}.ms'
    msolve.write_input(str(fpath),pol,p,names)
    run=msolve.run_msolve(str(fpath),timeout=240,threads=2,mode='g2',linalg=2,elim=4,elim_drl=0)
    print(unit,'complete block basis',digest(fpath),run.summary(),flush=True)
    if not run.answer.ok:sys.exit(3)
    answer=run.answer
bb=[msolve.parse_polynomial(g,names) for g in answer.basis]
assert any(any(sum(e[:4]) for e in d) for d in bb)
forms=[]
for d in bb:
    degree=max(sum(e[:-1]) for e in d)
    by={}
    for e,c in d.items():
        powers=(*e[:-1],degree-sum(e[:-1]))
        by.setdefault(powers,{})[e[-1]]=int(c)
    forms.append({k:nmod_poly([co.get(i,0) for i in range(max(co)+1)],p) for k,co in by.items()})
if unit=='Bs':
    ff=json.loads(Path('swarm/M83/runs/lists_65521.json').read_text())['Bs:1']['(b)']
    factors=[nmod_poly(f,p) for f in ff if len(f)>2]
    assert sorted(f.degree() for f in factors)==[2,2,2,6,6,9,11]
    if '--corner-quadratic' in sys.argv[3:]:
        factors=[nmod_poly([32790,32747,1],p)]
else:
    answer=msolve.read_answer(str(dest.parent/'bnnew.ms.out'),'g2'); assert answer.ok
    pars=['a2','a3','sig','zg','h0','g0']; fs=[]
    for poly in answer.basis:
        dd=msolve.parse_polynomial(poly,pars)
        if any(any(e[:-2]) for e in dd):continue
        co={}
        for e,c in dd.items():co[e[-2]]=(co.get(e[-2],0)+int(c)*pow(6,e[-1],p))%p
        fs.append(nmod_poly([co.get(i,0) for i in range(max(co)+1)],p))
    assert len(fs)==1; factors=[u for u,k in fs[0].factor()[1]]
    assert sorted(f.degree() for f in factors)==[1,11]
def fmt(f):
    return '+'.join(str(int(c))+(f'*t^{i}' if i else '') for i,c in enumerate(f) if c)
for f in factors:
    # Specialize after homogenizing each basis element to its full pre-specialization degree.
    ext=f.degree()>1; u=(None if ext else -int(f[0])*pow(int(f[1]),-1,p)%p)
    homogeneous=names[:-1]+['T']
    variables=','.join(homogeneous)
    head=f'ring r=({p},t),({variables}),dp;minpoly={fmt(f)};' if ext else f'ring r={p},({variables}),dp;'
    gs=[]
    for form in forms:
        terms=[]
        for ex,co in form.items():
            v=co%f if ext else int(co(u))
            if not v:continue
            terms.append('('+(fmt(v) if ext else str(v))+')'+''.join('*%s^%d'%(n,i) for n,i in zip(homogeneous,ex) if i))
        gs.append('+'.join(terms) or '0')
    r=singular.run(head+'ideal J='+','.join(gs)+';ideal G=std(J);print("DIM "+string(dim(G)));print("LENGTH "+string(mult(G)));',timeout=140,max_rss_gb=1.2)
    measured=[l for l in r.output.splitlines() if l.startswith(('DIM','LENGTH'))]
    print('FIBRE',list(map(int,f.coeffs())),r.ok,r.reason,round(r.seconds,2),measured,flush=True)
    if not r.ok or measured!=['DIM 1','LENGTH 20' if native else 'LENGTH 320']:
        print('Flatness check did not pass.',r.output[-300:])
        sys.exit(3)
