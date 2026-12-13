"""M186 check 4: rerun the referee's degree-37 control (swarm/M181/review/nine.py) unchanged, then a variant
at another rational point and another outer phase:  rho = 5/12 (|grad psi| = 13/12),  C = gamma |B_*|^2 / b
with gamma = -3/2.  The variant is produced by textual substitution of the referee's source, so it shares
the Gram solve (swarm/X155/review/frame.py) and the series arithmetic of swarm/M181/poly_jets.py.
It is a reproduction plus a second sample, not an independent derivation.
"""
import sys, io, contextlib, time
sys.path[:0] = ['swarm/M181/review', 'swarm/M181']
src = open('swarm/M181/review/nine.py').read()
def run(code, label):
    for mod in ('change',):
        sys.modules.pop(mod, None)
    buf = io.StringIO(); t0 = time.time()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, label, 'exec'), {'__name__': '__main__'})
    lines = [x for x in buf.getvalue().splitlines() if x.startswith(('degree', 'a37', 'PASS'))]
    return lines, time.time() - t0
out = []
l1, _ = run(src, 'nine.py')
out.append("original nine.py: " + " | ".join(l1))
var = src.replace('param=Ser([Fr(3,4),1]+[0]*10)', 'param=Ser([Fr(5,12),1]+[0]*10)')
var = var.replace('.sqrt(Fr(5,4))', '.sqrt(Fr(13,12))')
var = var.replace('"C":(G**2+1)/(R*G)}', '"C":-sp.Rational(3,2)*(G**2+1)/(R*G)}')
assert var != src and var.count('Fr(5,12)') == 1 and var.count('Fr(13,12)') == 1 and var.count('Rational(3,2)') == 1
l2, _ = run(var, 'nine_variant')
out.append("variant rho=5/12, C=-(3/2)|B|^2/b: " + " | ".join(l2))
print("\n".join(out))
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
