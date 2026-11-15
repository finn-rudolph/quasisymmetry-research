"""Recompute completed physical trust checkpoints and compare saved logs."""
import json,re,time
from decimal import Decimal
from pathlib import Path
import numpy as np
from decimal_tower import DecimalTower

start=time.monotonic();records=[];root=Path('swarm/X1/runs')
for suffix,logname in (('trust','projected_K16_trust.txt'),
                       ('gradient','projected_K16_gradient.txt'),
                       ('curvature','projected_K16_curvature.txt'),
                       ('order2_trust','projected_K16_order2_trust.txt')):
    source=root/f'projected_N5_K16_{suffix}.json';data=json.loads(source.read_text())
    log=(root/logname).read_text();assert 'TRUST DONE' in log
    assert data['status'] in ('iteration_limit','near_root_needs_refinement','no_accepted_trust_step')
    iterations=re.findall(r'TRUST ITER (\d+) raw (\S+) weighted (\S+) radius (\S+)',log)
    assert iterations
    tw=DecimalTower(5,16,True,digits=260)
    x=np.array([Decimal(v) for v in data['xf']],dtype=object)
    r,_=tw.residual(x);w=np.array([Decimal(v) for v in data['weights']],dtype=object)
    raw=max(abs(v) for v in r);weighted=sum(v*v for v in r*w).sqrt()
    def close(a,b):return abs(a-b)<=max(Decimal(1),abs(a),abs(b))*Decimal('1e-7')
    assert close(raw,Decimal(data['rawmax']))
    assert close(raw,Decimal(iterations[-1][1]))
    assert abs(weighted/Decimal(iterations[-1][2])-1)<Decimal('1e-7')
    units={name:str(x[tw.sl[nm].start+degree]) for name,nm,degree in
           (('sig1','sig',1),('kap0','kap',0),('j1','j1',0),('P1','P1',0))}
    assert all(abs(Decimal(v))>=Decimal('.05') for v in units.values())
    for nm in ('g4','lam4')+ (('g2','lam2') if data.get('order2_fixed') else ()):
        assert x[tw.sl[nm].start]==0
    records.append(dict(checkpoint=str(source),log=logname,status=data['status'],
        corrections=int(iterations[-1][0]),model=data.get('model','full'),
        curvature=data.get('curvature',False),order2_fixed=data.get('order2_fixed',False),
        weight_source=data['weight_source'],initial_weighted=iterations[0][2],
        recomputed_weighted=str(weighted),recomputed_rawmax=str(raw),units=units,
        seconds=data['seconds'],passed=True))
    print('PROJECTED CHECKPOINT AUDIT PASS',dict(suffix=suffix,corrections=records[-1]['corrections'],
        rawmax=f'{raw:.8E}',weighted=f'{weighted:.8E}'),flush=True)
result=dict(digits=260,records=records,seconds=time.monotonic()-start,passed=True)
(root/'projected_search_audit.json').write_text(json.dumps(result,indent=2))
print('ALL PROJECTED CHECKPOINTS PASS',len(records),'seconds',round(time.monotonic()-start,2),flush=True)
