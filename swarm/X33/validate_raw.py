"""All-level random chart/high-tail cross-check of three exact engines."""
import gzip,json,random,sys,time
from pathlib import Path
import numpy as np
from flint import nmod_mpoly_ctx
from model import Model
from validate import evaluate_terms
sys.path.insert(0,'swarm/X24')
from core_export import Circuit
from cart import Cart

t=time.time();refpath=Path('swarm/X24/runs/core_stage10_generic.json')
ref=json.loads(refpath.read_text());chart=json.loads(Path('swarm/X24/runs/chart29_generic.json').read_text())
circuit=Circuit();circuit.nodes=[]
for d in ref['nodes']['chunks']:
    circuit.nodes.extend(json.loads(gzip.decompress((refpath.parent/d['file']).read_bytes())))
records=[]
for p in (32003,32009):
    S=Cart(10,p);C=nmod_mpoly_ctx.get(['dummy'],p);proxy=Model.__new__(Model)
    proxy.C,proxy.S,proxy.prime=C,S,p
    lookup={}
    for i,(kind,l,co,mi) in enumerate(S.cols):
        mon=S.R.mons[mi] if kind in ('p','B') else (mi,)
        lookup[(kind,l,co,tuple(mon))]=i
    vi=[lookup[(v['kind'],v['level'],v['component'],tuple(v['monomial']))] for v in ref['variables']]
    rng=random.Random(330000+p)
    for it in range(3):
        point=[rng.randrange(p) for _ in chart['parameters']]
        X=np.array([rng.randrange(p) for _ in S.cols],dtype=np.int64)
        for d in chart['coefficients']:X[d['column']]=evaluate_terms(d['terms'],point,p)
        roots=circuit.evaluate([int(X[i]) for i in vi],p)
        f=S.fields(X);original=S.residual(X,f)
        assert not np.any(original[S.rowlev<=5])
        expected={'E1':[S.R.mul(f['F'],v) for v in f['E1']],
                  'E2':f['E2'],'E3':f['E3'],'Q':S.R.mul(f['F'],f['Q'])}
        for e in ref['equations']:
            a=expected[e['kind']][e['component']] if e['kind']=='E1' else expected[e['kind']]
            assert roots[e['node']]==int(a[S.R.idx[tuple(e['monomial'])]])
        proxy.X=[C.constant(int(v)) for v in X]
        for lev in range(2,11):
            vals=proxy.residual(lev)
            entries=[e for e in ref['equations'] if e['level']==lev]
            assert len(vals)==len(entries)
            assert all((int(v.coefficient(0)) if v else 0)==roots[e['node']] for v,e in zip(vals,entries))
        W=evaluate_terms(chart['ranktwo_W'],point,p)
        assert W==roots[ref['ranktwo_guard']['node']]
        r={'prime':p,'trial':it,'chart_parameters':29,'random_high_coefficients':795,
           'all_three_engines_agree_rows':1045,'chart_Z5_verified':True,'W':W}
        records.append(r);print(json.dumps(r),flush=True)
report={'scope':'Exact finite-field random checks, not a solution or identity proof',
        'records':records,'seconds':round(time.time()-t,3)}
Path('swarm/X33/runs/validation_raw.json').write_text(json.dumps(report,indent=2)+'\n')
