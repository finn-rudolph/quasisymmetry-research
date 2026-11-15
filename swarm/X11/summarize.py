"""Summarize saved finite trajectories; no inference of limiting behavior."""
import json,os
from pathlib import Path
os.environ['MPLCONFIGDIR']=str(Path('swarm/X11/.mpl_cache').resolve())
import numpy as np
import matplotlib.pyplot as plt
out=Path('swarm/X11/runs');rows=[];traces={};fig,axs=plt.subplots(2,2,figsize=(11,7.5))
keys=['normal_objective','invariant_cross','K4','normal_growth_low']
labels=['normalized stage-11 residual','normalized invariant cross E','magnetic Killing ratio K4','low finite-jet growth proxy']
for path in sorted(out.glob('*.jsonl')):
    rr=[json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    if not rr or not all(key in rr[0] for key in keys):continue
    last_path=out/(path.stem+'_last.json')
    last=json.loads(last_path.read_text()) if last_path.exists() else rr[-1]
    first=rr[0]
    if first.get('objective_name','').startswith('Phi_7'):
        print('SEPARATE Phi norm',path.stem,flush=True)
        continue
    # Infeasible homotopy outputs are failed starts, not trajectories on Z10.
    if last.get('constraint',float('inf'))>1e-10:
        print('EXCLUDED infeasible',path.stem,last.get('constraint'),flush=True)
        continue
    if last.get('reason')=='initial_or_accepted_guard_violation':
        print('EXCLUDED failed initial/accepted guard',path.stem,flush=True)
        continue
    rec=dict(tag=path.stem,iterations=last.get('iterations',last.get('it')),reason=last.get('reason','checkpoint_no_terminal_status'),
             start={k:first.get(k) for k in keys},end={k:last.get(k) for k in keys},
             G=last.get('G_normal'),C_over_u=last.get('C_over_u'),es_over_u4=last.get('es_over_u4'),
             constraint=last.get('constraint'),s46_relative=last.get('s46_relative'),
             gradient=last.get('gradient'),hessian_eigenvalues=last.get('hessian_eigenvalues'),
             guards=last.get('guards'),killing_singular_values=last.get('killing_singular_values'))
    if rec['gradient'] is not None:rec['gradient_over_value']=rec['gradient']/(.5*last['normal_objective']**2)
    rows.append(rec)
    if last.get('normal_objective') != rr[-1].get('normal_objective'):rr.append(last)
    elif last_path.exists():rr[-1]={**rr[-1],**last}
    traces[path.stem]=rr

chain=lambda prefix:sorted([t for t in traces if t.startswith(prefix)],key=lambda t:(len(t),t))
lineages={
    'B, free E':['first_B','unit_B'],
    'B, E=.004':['face_B','face_B_finer'],
    'near exact seed':['unit_pin','tight_pin','pin_polish','pin_polish4','pin_curve'],
    'X5 endpoint':chain('unit_x5'),
    'X5, E=.004':chain('face_x5'),
    'M2 endpoint':chain('unit_M2'),
    'C endpoint':chain('unit_C'),
    'fresh D':chain('unit_D_new'),
    'fresh E':chain('unit_E_new'),
    'D after Phi':chain('unit_D_phi'),
}
lineage_records=[]
for label,tags in lineages.items():
    rr=[rec for tag in tags for rec in traces.get(tag,[])]
    if not rr:continue
    first,last=rr[0],rr[-1]
    lineage_records.append(dict(name=label,tags=[tag for tag in tags if tag in traces],
        accepted=sum(bool(r.get('accepted')) for r in rr),
        initial_residual=first['normal_objective'],final_residual=last['normal_objective'],
        reduction_factor=first['normal_objective']/last['normal_objective'],
        E=last['invariant_cross'],G=last['G_normal'],K4=last['K4'],
        stage10_error=last['constraint'],reason=last.get('reason','checkpoint'),
        column_equilibration=last.get('column_equilibration',False)))
    for ax,key,ylabel in zip(axs.flat,keys,labels):
        ax.plot(np.arange(len(rr)),[x[key] for x in rr],'.-',label=label,ms=3,lw=1)
        ax.set_ylabel(ylabel);ax.set_xlabel('saved step, concatenated restarts');ax.grid(alpha=.25)
        if key!='normal_growth_low':ax.set_yscale('log')
axs[0,1].axhline(.003,color='k',ls=':',lw=1);axs[1,0].axhline(.001,color='k',ls=':',lw=1)
axs[1,0].axhline(.0003,color='gray',ls=':',lw=1)
fig.legend(*axs[0,0].get_legend_handles_labels(),loc='lower center',fontsize=8,ncol=5)
fig.suptitle('Finite guarded endpoint sequences; lines do not certify continuous paths',fontsize=11)
fig.tight_layout(rect=(0,.08,1,.96));fig.savefig(out/'trajectories.png',dpi=150)
(out/'summary.json').write_text(json.dumps(rows,indent=2))
(out/'lineages.json').write_text(json.dumps(lineage_records,indent=2))
md=['| lineage | accepted steps | initial residual | final residual | reduction | E | K4 | end |',
    '|---|---:|---:|---:|---:|---:|---:|---|']
for r in lineage_records:
    md.append(f"| {r['name']} | {r['accepted']} | {r['initial_residual']:.4e} | {r['final_residual']:.4e} | {r['reduction_factor']:.3g} | {r['E']:.4g} | {r['K4']:.4g} | {r['reason']} |")
(Path('swarm/X11')/'lineage_table.md').write_text('\n'.join(md)+'\n')
for r in rows:
    print(r['tag'],r['iterations'],r['reason'],'f %.4e -> %.4e'%(r['start']['normal_objective'],r['end']['normal_objective']),
          'E %.4g K4 %.4g'%(r['end']['invariant_cross'],r['end']['K4']),'relgrad',r.get('gradient_over_value'),flush=True)
