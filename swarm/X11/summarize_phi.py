"""Separate finite-trajectory ledger for the physical Phi tensor norm."""
import json, os
from pathlib import Path
os.environ['MPLCONFIGDIR'] = str(Path('swarm/X11/.mpl_cache').resolve())
import numpy as np
import matplotlib.pyplot as plt

out = Path('swarm/X11/runs')
tags = ['phi_descent_D', 'phi_scaled_endpoint'] + sorted(
    (p.stem for p in out.glob('phi_scaled_more*.jsonl')), key=lambda t: (len(t), t))
records, points = [], []
for tag in tags:
    path = out / (tag + '.jsonl')
    if not path.exists():
        continue
    rows = [json.loads(s) for s in path.read_text().splitlines() if s.strip()]
    if not rows:
        continue
    last_path = out / (tag + '_last.json')
    last = json.loads(last_path.read_text()) if last_path.exists() else rows[-1]
    if last['constraint'] > 1e-10:
        print('EXCLUDED infeasible', tag, last['constraint'])
        continue
    rec = dict(tag=tag, accepted=sum(bool(r.get('accepted')) for r in rows),
               initial=rows[0]['normal_objective'], final=last['normal_objective'],
               constraint=last['constraint'], E=last['invariant_cross'],
               G=last['G_normal'], K4=last['K4'], es=last['es_over_u4'],
               fiber_gap=last['gap_fiber'], reason=last.get('reason', 'checkpoint'),
               relative_gradient=last.get('gradient_over_value'))
    records.append(rec)
    if rows[-1]['normal_objective'] != last['normal_objective']:
        rows.append(last)
    else:
        rows[-1] = {**rows[-1], **last}
    points.extend(rows)
    print(json.dumps(rec))

if points:
    fig, axs = plt.subplots(2, 2, figsize=(10, 7))
    fields = [('normal_objective', 'physical Phi tensor residual', True),
              ('gap_fiber', 'reported fiber gap (decades)', False),
              ('invariant_cross', 'normalized invariant cross E', True),
              ('K4', 'physical magnetic Killing ratio K4', True)]
    for ax, (key, label, log) in zip(axs.flat, fields):
        ax.plot(np.arange(len(points)), [r[key] for r in points], '.-', ms=3)
        ax.set_xlabel('saved endpoint, concatenated restarts')
        ax.set_ylabel(label)
        ax.grid(alpha=.25)
        if log:
            ax.set_yscale('log')
    axs[0, 1].axhline(4, color='k', ls=':', lw=1)
    axs[0, 1].set_title('Gap depends on elimination coordinates', fontsize=9)
    axs[1, 0].axhline(.003, color='k', ls=':', lw=1)
    axs[1, 1].axhline(.0003, color='k', ls=':', lw=1)
    fig.suptitle('Separate Phi norm experiment; lines do not certify continuous paths', fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, .96))
    fig.savefig(out / 'phi_trajectories.png', dpi=150)

(out / 'phi_summary.json').write_text(json.dumps(records, indent=2))
lines = ['| run | accepted | initial Phi norm | final Phi norm | stage10 error | E | K4 | fiber gap | end |',
         '|---|---:|---:|---:|---:|---:|---:|---:|---|']
for r in records:
    lines.append(f"| {r['tag']} | {r['accepted']} | {r['initial']:.5g} | {r['final']:.5g} | "
                 f"{r['constraint']:.3g} | {r['E']:.5g} | {r['K4']:.5g} | {r['fiber_gap']:.4g} | {r['reason']} |")
Path('swarm/X11/phi_lineage_table.md').write_text('\n'.join(lines)+'\n')
