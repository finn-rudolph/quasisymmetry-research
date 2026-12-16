"""Recreate X240 direct trials with X254 launch inputs, check hashes and results."""
import json
from pathlib import Path
import subprocess as sp
import tempfile
import sys

def show(spec):
    return sp.check_output(['git', 'show', spec])

cases = json.loads(show('ef98fab:swarm/X240/sources.json'))
jobs = dict(Bound=33144405, Full=33144407, Half=33144409, columns=33143664,
            before=33144784, clip=33273070, half=33144404)
logs = Path('rounds/R24/cluster_out')
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)
    script = path / 'sources.py'
    script.write_bytes(show('ef98fab:swarm/X240/sources.py'))
    qs = 'lean-pressure/QS'
    sp.run(['tar', 'xf', '-', '-C', tmp], check=True,
           input=sp.check_output(['git','archive','8b508b7',qs+'/Proofs/QuarticRigidity*']))
    (path/'lean-pressure/scratch').mkdir()
    for mode,job in jobs.items():
        spec = cases[mode]
        sp.run(['tar', 'xf', '-', '-C', tmp], check=True,
               input=sp.check_output(['git','archive',spec['driver'],'swarm/X240']))
        local = json.loads(sp.check_output([sys.executable,str(script),mode],
                           cwd=path/'lean-pressure'))[mode]
        log = (logs/f'X240_{mode}'/f'{mode}_{job}.txt').read_text()
        records = [json.loads(s[5:]) for s in log.splitlines() if s.startswith('X240 {')]
        matched = []
        for label,arm in local.items():
            if '-one-' not in label or not label.endswith('-0'):
                continue
            assert spec['arms'][label] == arm, (mode,label)
            hit, = [r for r in records if r['event']=='module' and r['case']==label]
            assert hit['sha']==arm['modules']['Bench0']['sha']
            if label == 'Bound-one-8-0' and mode=='before':
                assert hit['rc']==1 and hit['status']=='error'
                continue
            assert hit['rc']==0 and hit['status']=='ok' and hit['audit']
            assert hit['roots']==len(arm['targets'])>0
            matched.append(label.split('-')[0])
        assert len(matched)==dict(Bound=11,Full=15,Half=5,columns=14,before=2,clip=1,half=1)[mode]
        print(mode,job,len(matched),*matched,flush=True)
