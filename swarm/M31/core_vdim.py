"""exact count for the core of (AX)(i) at a rational point: vdim of the stage <= 9 ideal mod p (Singular), and whether the
full system is the unit ideal (mod p and over Q).  usage: core_vdim.py h0 g0 s0 [p]"""
import sys, os, pickle, subprocess, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); RUNS = os.path.join(HERE, 'runs')
X = ['a2v', 'nr2', 'ni2', 'nr3', 'ni3']
tag = '_'.join(sys.argv[1:4]).replace('/', 'o')
p = int(sys.argv[4]) if len(sys.argv) > 4 else 65521
spec = pickle.load(open(os.path.join(RUNS, 'i3_core_at_%s.pkl' % tag), 'rb'))
def fmt(sd, q):
    ts = []
    for xk, v in sd.items():
        if v == 0:
            continue
        c = (v.numerator * pow(v.denominator, -1, q)) % q if q else v
        if c == 0:
            continue
        mon = '*'.join('%s^%d' % (n, e) for n, e in zip(X, xk) if e)
        ts.append('(%s)%s' % (c, '*' + mon if mon else ''))
    return '+'.join(ts)
for q in (p, 0):
    s9 = [fmt(sd, q) for st, sd in spec if st <= 9]
    s10 = [fmt(sd, q) for st, sd in spec if st == 10]
    scr = 'ring r = %d, (%s), dp;\noption(redSB);\nideal I9 = %s;\nideal G9 = std(I9);\nprint("char %d: stage<=9: dim " + string(dim(G9)) + " vdim " + string(vdim(G9)));\n' % (q, ','.join(X), ',\n'.join(s9), q)
    scr += 'ideal I = G9, %s;\nideal G = std(I);\nprint("char %d: all stages: size " + string(size(G)) + " first " + string(G[1]));\nquit;\n' % (',\n'.join(s10), q)
    t0 = time.time()
    r = subprocess.run(['taskset', '-c', '0-5', 'timeout', '600', 'Singular', '-q'], input=scr, capture_output=True, text=True)
    print('\n'.join(l[:200] for l in r.stdout.strip().split('\n')[-2:]), '(%.1fs)' % (time.time() - t0), flush=True)
