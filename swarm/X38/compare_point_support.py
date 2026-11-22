# Last updated 2026-11-21 19:10 by X38 (Codex)
"""Compare already verified point cofactor supports to the learned full support."""
import hashlib
import json
from pathlib import Path
import subprocess

base=Path('swarm/X38')
stamp='Last updated '+subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X38 (Codex)\n'
for P,suffix in [(2147483647,'l11_w2,1,3,2,5,1'),(2147483629,'l11_p2')]:
    source=base/f'work/{suffix}.supp'
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    priorlog=(base/f'runs/{suffix}_support.txt').read_text()
    assert digest in priorlog
    data=json.loads(source.read_text())
    support=[{tuple(map(int,e)) for e in es} for es in data['support']]
    assert len(support)==53 and sum(map(len,support))==1206
    # Every point lift was independently multiplied against all52 original
    # rows. Append a zero exponent for the plane inverse variable, and a zero
    # cofactor for its extra guard row, preserving original generator indices.
    actual=[set() for _ in support]
    for line in (base/f'runs/conic_point_{P}.singular.txt').read_text().splitlines():
        if line.startswith('X38_CF '):
            i,c,ex=line[7:].split('|')
            assert int(c)%P
            actual[int(i)-1].add(tuple(map(int,ex.split(',')))+(0,))
    missing=[len(a-s) for a,s in zip(actual,support)]
    unused=[len(s-a) for a,s in zip(actual,support)]
    record=dict(P=P,learned_support_sha256=digest,learned_columns=sum(map(len,support)),
                point_cofactor_terms=sum(map(len,actual)),outside_learned_support=sum(missing),
                unused_learned_support=sum(unused),identical_support=actual==support,
                scope='one actual residual point atP1; one conic sample atP2; no uniform support claim')
    print('POINT_SUPPORT_COMPARISON',json.dumps(record,sort_keys=True),flush=True)
    (base/f'runs/conic_learned_support_{P}.txt').write_text(stamp+json.dumps(data,sort_keys=True)+'\n')
