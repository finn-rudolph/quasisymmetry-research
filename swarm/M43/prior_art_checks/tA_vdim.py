"""prior M43, test A: vdim of the symbolic stage-9 core at p0 and at random points (Singular, mod p), off qslib."""
import sys, os, subprocess, random, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm42'))
from m42lib import *
sym = load_sym()
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
pts = [P0] + [tuple(Fraction(random.randint(-900, 900), random.randint(1, 97)) for _ in range(3)) for _ in range(2)]
for p in (32003,):
    for pt in pts:
        spec = specialise(sym, pt)
        scr = 'ring r = %d, (%s), dp;\noption(redSB);\nideal F = %s;\nideal G = std(F);\nprint("vdim " + string(vdim(G)) + " dim " + string(dim(G)));\nquit;\n' % (p, ','.join(X), ',\n'.join(to_str(q, X, p) for q in spec))
        t = time.time()
        r = subprocess.run(['timeout', '500', 'Singular', '-q'], input=scr, capture_output=True, text=True)
        print(p, [str(v) for v in pt], r.stdout.strip(), r.stderr.strip()[-200:], '%.1fs' % (time.time() - t), flush=True)
