import sys, os, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
guards = ['g0', 'h0', '16*h0+g0']
S = SLP(os.path.join(RUNS, 'iib_L9.json'), guards, extra_names=['tt'])
order = ['s1v', 's2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
n = S.gen['nr3']
for k in active:
    S.set_shadow(k, n)
cof = [S.cof(k) for k in active]
t0 = time.time()
mode = sys.argv[1]
if mode == 'std':
    scr = 'ring r = 0, (tt,a4v,a3v,a2v,nr3,h0,g0), dp;\nideal I = %s,\n1 - tt*g0*h0*(16*h0+g0);\nideal G = std(I);\nprint("SIZE"); size(G); G[1];\nquit;\n' % ',\n'.join(str(f) for f in cof)
    print(singular(scr, 900)[-300:], '%.1fs' % (time.time() - t0))
else:
    us = sing_rabinowitsch([str(f) for f in cof], 'g0*h0*(16*h0+g0)', ['a4v', 'a3v', 'a2v', 'nr3', 'h0', 'g0'], timeout=900)
    print('rabinowitsch chart A+B:', None if us is None else ([len(u) for u in us], max(len(u) for u in us)), '%.1fs' % (time.time() - t0))
