"""M65 s10: real points of the stage-9 fibre of CORE10 at a rational parameter point (msolve real root isolation over
Q, as prior/realfib.py), saved as boxes for later Newton / matching.  usage: s10_fibre.py h,g,s  -> runs/fib_<tag>.boxes.txt"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault('M65_WORK', os.path.join(HERE, 'work'))
os.makedirs(os.environ['M65_WORK'], exist_ok=True)
sys.path.insert(0, os.path.join(HERE, 'prior'))
import realfib as RF

par = tuple(Fraction(x) for x in sys.argv[1].split(','))
core = RF.load_core()
t0 = time.time()
wi, boxes, dt = RF.run_point(core, par, 128, timeout=1500)
tag = '%s_%s_%s' % tuple(str(p).replace('/', 'o').replace('-', 'm') for p in par)
src = os.path.join(os.environ['M65_WORK'], 'm65_fib_%s.ms.out' % tag)
dst = os.path.join(HERE, 'runs', 'fib_%s.boxes.txt' % tag)
open(dst, 'w').write(open(src).read())
print('P = %s: msolve %.1f s, input sha256 %s, %d real points -> %s' % (par, dt, wi.sha256[:12], len(boxes), dst))
