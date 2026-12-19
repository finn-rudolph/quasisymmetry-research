"""Module times and process peaks stated in the free text of the job registers' OUT rows.

The Lake logs list a module only when it prints messages; many dedicated timings live only in register prose
("FiveShape 21591.34 s wall, ... 381672768 KiB process peak"). This lists every OUT row of rounds/R24/JOBS.md and
rounds/pressure-verification/JOBS.md whose text names something with a time of at least 1,000 s, with the
process or job peaks stated in the same row, for manual mapping to modules (register_map in cost_map.md).
Usage: python swarm/M273/register_times.py
"""
import os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
STOP = {'Logs', 'No', 'The', 'Both', 'All', 'Keep', 'At', 'Earlier', 'Previous', 'Job', 'Whole', 'Total', 'Restore',
        'Measured', 'Steps', 'Its', 'Full', 'Direct', 'Lake', 'Reuse', 'Await', 'Preserve', 'COMPLETED', 'FAILED',
        'Wall', 'Timed', 'One', 'Batch', 'Peak', 'Target', 'Stage', 'Expected', 'Each', 'This', 'Only', 'Checks'}
for f in ['rounds/R24/JOBS.md', 'rounds/pressure-verification/JOBS.md']:
    for line in open(os.path.join(ROOT, f), encoding='utf-8'):
        p = line.split('|')
        if len(p) < 6 or p[3].strip() != 'OUT':
            continue
        job, jid, txt = p[2].strip(), p[4].strip(), p[5]
        tail = txt.split('Logs', 1)[-1]
        hits = re.findall(r'([A-Z][\w.]*[a-z][\w.]*)\b[^.;|]{0,45}?(\d[\d,]*(?:\.\d+)?) ?s\b', tail)
        big = [(n, v) for n, v in hits if float(v.replace(',', '')) >= 1000 and n not in STOP]
        peaks = re.findall(r'(\d{8,}) ?KiB', tail)
        if big:
            print('%-22s %-9s %s | peaks GiB %s' % (job[:22], jid, big[:5],
                                                   [round(int(x) / 2 ** 20) for x in peaks[:4]]))
