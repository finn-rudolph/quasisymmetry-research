"""M62 Part A item 3: run both checkers on the controls and on every fault file of faults.py; one log per run in
<scratch>/faults/logs, verdict lines collected here.

usage: run_faults.py <scratch dir m62>     (expects harm_sym.sing, harm_elim.out.core(.log), qexp_sym_L10.json, faults/)
"""
import sys, os, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
S = sys.argv[1]
F = os.path.join(S, 'faults')
LOGS = os.path.join(F, 'logs')
os.makedirs(LOGS, exist_ok=True)
C10 = os.path.join(ROOT, 'rounds', 'R8', 'cluster_out', 'M43_CORE10', 'coresym_L10.json.gz')
QJ = os.path.join(S, 'qexp_sym_L10.json')
LOG = os.path.join(S, 'harm_elim.out.core.log')
py = sys.executable


def run(tag, args):
    t0 = time.time()
    r = subprocess.run([py] + args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
    out = r.stdout.decode()
    open(os.path.join(LOGS, tag + '.txt'), 'w').write(out)
    v = [l for l in out.splitlines() if l.startswith(('A1 ', 'A2 ')) or 'Traceback' in l or 'Error' in l]
    print('%-22s exit %d %5.1fs  %s' % (tag, r.returncode, time.time() - t0, ' | '.join(v) if v else 'NO VERDICT LINE'), flush=True)


fl, sg = os.path.join(HERE, 'chk_flint.py'), os.path.join(HERE, 'chk_sing.py')
# (A1) faults in the dump
for name in ('dump_coef', 'dump_term', 'dump_swap', 'dump_raw'):
    d = os.path.join(F, name + '.sing')
    w = os.path.join(F, 'w_' + name); os.makedirs(w, exist_ok=True)
    run('a1_flint_' + name, [fl, 'a1', d, QJ])
    run('a1_sing_' + name, [sg, 'a1', d, QJ, w])
# (A2) faults in the core
for name in ('core_coef', 'core_term', 'core_swap'):
    c = os.path.join(F, name)
    w = os.path.join(F, 'w_' + name); os.makedirs(w, exist_ok=True)
    run('a2_flint_' + name, [fl, 'a2', c, LOG, C10])
    run('a2_sing_' + name, [sg, 'a2', c, LOG, C10, w])
# (A2) after the raw-row fault: M50's elimination (unchanged) on dump_raw.sing, then both checkers
er = os.path.join(F, 'raw_elim.out')
t0 = time.time()
r = subprocess.run([py, os.path.join(ROOT, 'swarm', 'M50', 'elim_line.py'), os.path.join(F, 'dump_raw.sing'), er, 'sym'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
open(os.path.join(LOGS, 'raw_elim.txt'), 'w').write(r.stdout.decode())
print('elim_line.py on dump_raw.sing: exit %d, %.1fs; core %d lines' % (
    r.returncode, time.time() - t0, sum(1 for l in open(er + '.core')) if os.path.exists(er + '.core') else -1), flush=True)
w = os.path.join(F, 'w_raw_core'); os.makedirs(w, exist_ok=True)
run('a2_flint_raw', [fl, 'a2', er + '.core', er + '.core.log', C10])
run('a2_sing_raw', [sg, 'a2', er + '.core', er + '.core.log', C10, w])
