"""M149 brief writer: the README's pivot statements, exact at random points.
C3 = 16 t^-1 c d ((r2 + s2)/2 - A) for arbitrary r2, s2; and, with r2 = A + e, s2 = A - e and arbitrary r3, s3,
W11 = 32 c d (Deta - D_e), Deta = (r3 - u r2 - s3 + v s2)/2. Here q_j = c r_j, qb_j = d s_j (q1 = c u, qb1 = d v)."""
import random, sys
from fractions import Fraction as Fr
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M149/attach/rows"))
import laurent, qform
Q = qform.load(ROOT / "swarm/M149/attach/rows"); L = laurent.load(ROOT / "swarm/M149/attach/rows")
random.seed(11)
rnd = lambda: Fr(random.choice([-1, 1]) * random.randint(1, 9), random.randint(1, 5))
for trial in range(3):
    pt = {k: rnd() for k in laurent.ALL}
    c, d, u, v, e, t = (pt[k] for k in "cduvet")
    A = laurent.ev(L.A, pt); E = laurent.ev(L.field["e"], pt)
    r2, s2, r3, s3 = rnd(), rnd(), rnd(), rnd()
    qp = {k: pt[k] for k in laurent.CONST}
    qp.update(t=t, a=pt["a"], q0=c, qb0=d, q1=c*u, qb1=d*v, q2=c*r2, qb2=d*s2, q3=c*r3, qb3=d*s3)
    assert qform.ev(Q["C3"], qp) == 16 / t * c * d * ((r2 + s2) / 2 - A)
    qp.update(q2=c*(A + e), qb2=d*(A - e))
    deta = (r3 - u*(A + e) - s3 + v*(A - e)) / 2
    assert qform.ev(Q["W11"], qp) == 32 * c * d * (deta - E)
print("PASS: C3 = 16 t^-1 cd ((r2+s2)/2 - A); W11 = 32 cd (Deta - D_e) given C3 (3 random points each)")
