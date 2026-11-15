"""Count explicit guard rejection reasons; one trial can flag several guards."""
import json
from pathlib import Path
from collections import Counter
out=Path('swarm/X11/runs');records=[]
for path in sorted(out.glob('*.jsonl')):
    rows=[json.loads(s) for s in path.read_text().splitlines() if s.strip()]
    counts=Counter()
    for row in rows:
        for trial in row.get('trials',[]):
            counts.update(trial.get('guards_violated',{}).keys())
    r=dict(tag=path.stem,accepted=sum(bool(x.get('accepted')) for x in rows),
           explicit_guard_rejections=dict(counts))
    if rows and 'killing_singular_values' in rows[0]:
        r['initial_K_extremes']=[rows[0]['killing_singular_values'][0],rows[0]['killing_singular_values'][-1]]
        last=out/(path.stem+'_last.json')
        endpoint=json.loads(last.read_text()) if last.exists() else rows[-1]
        r['final_K_extremes']=[endpoint['killing_singular_values'][0],endpoint['killing_singular_values'][-1]]
    records.append(r)
    print(json.dumps(r),flush=True)
(out/'guard_rejections.json').write_text(json.dumps(records,indent=2))
