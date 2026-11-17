import sys, os, time, subprocess, itertools
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
S = SLP(os.path.join(RUNS, 'iib_A_L10.json'), ['h0', 's1v'], extra_names=['tt'])
order = ['s2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6', 's6v', 'ni7', 'nr7']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
act2, piv2 = linear_elim(S, active, ['a3v', 'a4v', 'a5v', 'a6v'], pars=('h0', 's1v'), verbose=False)
info = [(S.stage[k], len(S.el[k]), S.deg(S.el[k], 'a2v'), S.deg(S.el[k], 'nr3'), S.deg(S.el[k], 's1v'), k) for k in act2]
info.sort()
for t in info:
    print('stage %d: %d terms, deg a2 %d, n %d, s1 %d (element %d)' % t)
def ms_unit(ks, p=65521, tmo=120):
    import re
    polys = [re.sub(r'(?<![\^\w])\d+', lambda m: str(int(m.group(0)) % p), str(S.el[k]).replace(' ', '')) for k in ks] + ['1-tt*s1v*h0']
    path = os.path.join(RUNS, 'tmp_D2.ms')
    open(path, 'w').write('tt,a2v,nr3,s1v,h0\n%d\n' % p + ',\n'.join(polys) + '\n')
    if os.path.exists(path + '.out'):
        os.remove(path + '.out')
    subprocess.run(['taskset', '-c', '0-1', 'timeout', str(tmo), 'msolve', '-g', '2', '-t', '2', '-f', path, '-o', path + '.out'], capture_output=True)
    txt = open(path + '.out').read() if os.path.exists(path + '.out') else ''
    return txt.replace(' ', '').replace('\n', '').endswith('[1]:')
ks_all = [t[-1] for t in info]
st9 = [t[-1] for t in info if t[0] <= 9]
print('all 18:', ms_unit(ks_all), ' stage <= 9 only (%d):' % len(st9), ms_unit(st9))
# greedy minimal subset
cur = list(ks_all)
for k in list(reversed(ks_all)):
    trial = [x for x in cur if x != k]
    if len(trial) >= 2 and ms_unit(trial):
        cur = trial
print('greedy minimal subset: %d polys:' % len(cur), [(S.stage[k], len(S.el[k]), S.deg(S.el[k], 'a2v')) for k in cur])
import pickle
pickle.dump([str(S.el[k]) for k in cur], open(os.path.join(RUNS, 'tmp_D2.pkl'), 'wb'))
