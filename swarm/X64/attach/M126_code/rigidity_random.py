"""Evidence for the density of nondegenerate Killing jets: run the exact certificate of Theorem 5 at random rational
Killing data (K, tau0, Q0 random Gaussian rationals; the free constants are the fixed values used in rigidity_cert).
Run: python3 code/rigidity_random.py [n]"""
import sys, random, io, contextlib
from fractions import Fraction as Fr
import rigidity_cert as rc

n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
random.seed(7)
rf = lambda: Fr(random.randint(-9, 9), random.randint(2, 7))
good = 0; bad = []
for k in range(n):
    while True:
        K = rc.GQ(rf(), rf()); Q0 = rc.GQ(rf(), rf()); tau0 = rf()
        if K.is_zero() or Q0.is_zero():
            continue
        g = rc.GQ(0, tau0) * K + 2 * K.conj() * Q0
        if (K.conj() * g).b != 0:
            break
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rk, nc = rc.main(11, tau0=tau0, Q0=Q0, K=K)
        hF = 4 * (Q0 * Q0.conj()).a - tau0 * tau0
        ok = (rk == nc - 9)
        good += ok
        if not ok:
            bad.append((K, tau0, Q0, rk))
        print("K=%s tau0=%s Q0=%s  hF=%s (%s)  rank %d/%d %s" % (K, tau0, Q0, hF, "ell" if hF < 0 else "hyp", rk, nc, "OK" if ok else "DEGENERATE"), flush=True)
    except AssertionError as e:
        print("K=%s tau0=%s Q0=%s  assertion failed: %s" % (K, tau0, Q0, e), flush=True)
        bad.append((K, tau0, Q0, 'assert'))
print("nondegenerate: %d of %d" % (good, n))
