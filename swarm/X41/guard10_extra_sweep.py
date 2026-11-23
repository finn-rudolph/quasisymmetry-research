# Last updated 2026-11-22 23:54 by X41 (Codex)
"""Sequential discovery across every original guard-line offset chart."""
import argparse,json,subprocess,sys
from pathlib import Path
import guard10_extra_input as gen
import small_strict_solve as solve
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521);a=ap.parse_args()
rows=[]
for line,n in [('g_m16',3),('g_m8',3),('g_2',4),('g_8',3)]:
 for chart in range(n):
  tag=f'guard10_extra_{line}_e{chart}_p{a.prime}'
  sys.argv=['guard10_extra_input.py','--line',line,'--chart',str(chart),'--prime',str(a.prime)];gen.main()
  sys.argv=['small_strict_solve.py','--input',str(H/'runs'/f'{tag}.ms'),'--tag',tag,'--rss-kb','300000'];solve.main()
  rows.append(json.loads((H/'runs'/f'{tag}.json').read_text()))
  out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','prime':a.prime,'results':rows,'scope':'Solver CLAIMs only; exact source certificates and characteristic-zero coverage required.'}
  (H/'runs'/f'guard10_extra_sweep_p{a.prime}.json').write_text(json.dumps(out,indent=2)+'\n')
print('SWEEP_COMPLETE',len(rows),flush=True)
