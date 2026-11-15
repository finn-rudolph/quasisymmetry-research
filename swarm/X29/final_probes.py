"""Serial bounded follow-ups; all subprocesses use the lane runner."""
import json
import os
from pathlib import Path
import subprocess
import time

OUT = Path('swarm/X29/runs')
SUMMARY = OUT/'final_probes.json'
records = []


def run(label, script, args, seconds):
    log = OUT/(label+'.txt')
    command = ['swarm/sw', 'run', 'X29', 'swarm/X29/'+script, *args]
    env = dict(os.environ, SW_TIMEOUT=str(seconds), SW_MEM_GB='4')
    started = time.time()
    print('START', label, 'limit', seconds, flush=True)
    with log.open('w') as stream:
        completed = subprocess.run(command, env=env, stdout=stream, stderr=subprocess.STDOUT)
    record = dict(label=label, command=command, seconds_limit=seconds,
                  returncode=completed.returncode, seconds=time.time()-started, log=str(log))
    records.append(record)
    SUMMARY.write_text(json.dumps(records, indent=2))
    print('END', json.dumps(record), flush=True)
    return completed.returncode


run('a0_alt_dual_hardened_verify', 'dual_certificate.py',
    [str(OUT/'a0_alt_fixed_support_p32003.json'), '--tag', 'a0_alt_dual', '--verify-only'], 60)

generic_model = OUT/'generic_s_p32003_L11.json'
if generic_model.exists():
    run('generic_s_p32003_L11_solve', 'solve_slice.py',
        [str(generic_model), '--prime', '32003', '--seconds', '180', '--tool', 'msolve'], 210)

for prime in (32003, 32009):
    tag = f'h0_Wm2_p{prime}'
    rc = run(tag+'_compact', 'compact_model.py',
             [str(OUT/f'h0_1_p{prime}_L11.json'), '--specialize', 'rankW=-2', '--tag', tag], 30)
    if rc == 0:
        run(tag+'_solve', 'solve_slice.py',
            [str(OUT/(tag+'.json')), '--prime', str(prime), '--seconds', '150', '--tool', 'msolve'], 180)

tag = 'h0_Wp2_Q'
rc = run(tag+'_build', 'polynomial_units.py',
         ['--stage', '11', '--pars', '1,0,1,1,1', '--free', '', '--localize', '',
          '--relations', '', '--unit-polynomial', 'rankW+2', '--prime', '0', '--span',
          '--stop-terms', '3000000', '--tag', tag], 600)
model = OUT/(tag+'_L11.json')
if rc == 0 and model.exists():
    compact = tag+'_L11_compact'
    rc = run(compact+'_driver', 'compact_model.py', [str(model), '--tag', compact], 60)
    if rc == 0:
        for prime in (32003, 32009):
            run(compact+f'_p{prime}_solve', 'solve_slice.py',
                [str(OUT/(compact+'.json')), '--prime', str(prime), '--seconds', '180', '--tool', 'msolve'], 210)

tag = 'a0_sw_hunit_p32003'
rc = run(tag+'_build', 'polynomial_units.py',
         ['--stage', '11', '--pars', '0,1,1,2,1', '--free', 's,w', '--localize', 's,w',
          '--relations', 'h=2+w;omega=2-s', '--unit-polynomial', 'w+2', '--prime', '32003',
          '--span', '--stop-terms', '3000000', '--tag', tag], 600)
model = OUT/(tag+'_L11.json')
if rc == 0 and model.exists():
    compact = tag+'_L11_compact'
    rc = run(compact+'_driver', 'compact_model.py', [str(model), '--tag', compact], 60)
    if rc == 0:
        run(compact+'_solve', 'solve_slice.py',
            [str(OUT/(compact+'.json')), '--prime', '32003', '--seconds', '180', '--tool', 'msolve'], 210)

# A generic Q(s) result applies only off its explicitly saved exceptional
# denominator locus; it never classifies the whole physical parameter line.
run('a0_s_L10_generic_Q_driver', 'parameter_eliminate.py',
    [str(OUT/'a0_s_Q_L10.json'), '--parameters', 's', '--mode', 'generic',
     '--prime', '0', '--seconds', '180', '--certificate', '--label', 'bounded'], 210)
print('ALL SERIAL PROBES ENDED', flush=True)
