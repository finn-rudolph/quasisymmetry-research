"""Write a compact endpoint ledger from completed/interrupted saved records."""
import json,sys
from pathlib import Path
out=Path('swarm/X11/runs')
lines=['| run | residual | stage10 error | E | G | K4 | C/u | e_s/u^4 | growth low/high | s46/s1 | status |',
       '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|']
for tag in sys.argv[1:]:
    r=json.loads((out/(tag+'_last.json')).read_text())
    f=lambda key:format(r[key],'.5g')
    lines.append('| '+tag+' | '+' | '.join(f(k) for k in
        ['normal_objective','constraint','invariant_cross','G_normal','K4','C_over_u','es_over_u4'])+
        ' | '+f('normal_growth_low')+'/'+f('normal_growth')+' | '+f('s46_relative')+
        ' | '+r.get('reason','checkpoint_no_terminal_status')+' |')
(Path('swarm/X11')/'endpoint_table.md').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines))
