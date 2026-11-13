import sys, pickle, numpy as np
np.set_printoptions(precision=3, suppress=True, linewidth=220)
for fn in sys.argv[1:]:
    p = pickle.load(open(fn, 'rb'))
    print(fn.split('/')[-1], "G", p['G'], "iota", p['iota'], "pp", p['pp'], "I", p['I'])
    print("   axis mode0", p['x'][0][0, 0], " axis modes 1 (cos,sin):", p['x'][0][0, 1], p['x'][0][0, 2])
    print("   per order: |phi-dependent| / |phi-independent| =", ["%.2f" % (np.linalg.norm(a[:, 1:]) / np.linalg.norm(a[:, :1])) for a in p['x']],
          " |x_n| =", ["%.2f" % np.linalg.norm(a) for a in p['x']])
    print("   B consts", [b[:, 0] for b in p['B']])
