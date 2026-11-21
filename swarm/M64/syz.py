"""M64: the first-order syzygy of the chi-only system (T, D), exact over Q.

For ANY harmonic chi (B = grad chi), F = |B|^2, G = B.grad F, H = B.grad G, N = grad F x grad G,
T = N.grad H, W = N.B, D = N.grad W, A' = B x grad F, and the slaved field u := N / W:
  (I1)  u.B = 1, u.grad F = 0, u.grad G = 0                       (by construction)
  (I2)  W^2 [u, B] = T A'      i.e.  W (N.grad B - B.grad N) + (B.grad W) N = T A'
  (I3)  W^2 div u = -D
  (I4)  A'.grad(T / W^2) = B.grad(D / W^2)   i.e.  W (A'.grad T - B.grad D) = 2 (T A'.grad W - D B.grad W)
(I4) is the syzygy div [u, B] = -B.grad(div u) of the witness system (M18 Lemma 1 (d)) in the gauge u = N / W.
Checked here as polynomial identities for random harmonic chi of degree <= DEG without any symmetry.
usage (repository root): swarm/sw run M64 swarm/M64/syz.py [DEG=4] [seed=1]
"""
import sys, random, time
from fractions import Fraction
from flint import fmpq_mpoly_ctx, fmpq, Ordering

DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 4
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
random.seed(seed)
t0 = time.time()
ctx = fmpq_mpoly_ctx.get(['x', 'y', 'z'], Ordering.degrevlex)
x, y, z = ctx.gens()
ZERO = ctx.from_dict({})


def d(f, i):
    return f.derivative(i)


def grad(f):
    return [d(f, 0), d(f, 1), d(f, 2)]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def adv(a, v):
    """(a.grad) v"""
    return [dot(a, grad(c)) for c in v]


def lap(f):
    return d(d(f, 0), 0) + d(d(f, 1), 1) + d(d(f, 2), 2)


def harmonic(deg):
    """random harmonic polynomial of degree <= deg: for each degree k, project a random polynomial"""
    out = ZERO
    for k in range(1, deg + 1):
        # harmonic polynomials of degree k: real and imaginary parts of (x + i(y cos t + z sin t))^k with rational
        # (cos, sin) = ((1-t^2)/(1+t^2), 2t/(1+t^2)); span all of H_k for enough t
        for _ in range(2 * k + 1):
            t = Fraction(random.randint(-5, 5), random.randint(1, 4))
            c, s = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
            v = y * fmpq(c.numerator, c.denominator) + z * fmpq(s.numerator, s.denominator)
            re, im = ctx.from_dict({(0, 0, 0): 1}), ZERO
            for _ in range(k):
                re, im = re * x - im * v, re * v + im * x
            a = Fraction(random.randint(-9, 9), random.randint(1, 5))
            b = Fraction(random.randint(-9, 9), random.randint(1, 5))
            out = out + re * fmpq(a.numerator, a.denominator) + im * fmpq(b.numerator, b.denominator)
    return out


chi = harmonic(DEG)
assert lap(chi).is_zero()
B = grad(chi)
F = dot(B, B)
gF = grad(F)
G = dot(B, gF)
gG = grad(G)
H = dot(B, gG)
N = cross(gF, gG)
T = dot(N, grad(H))
W = dot(N, B)
D = dot(N, grad(W))
A = cross(B, gF)
print('chi: degree %d, %d terms; deg T %d, deg W %d, deg D %d (%.1fs)' % (DEG, len(chi), T.total_degree(),
      W.total_degree(), D.total_degree(), time.time() - t0), flush=True)
# (I2)
NB = adv(N, B)
BN = adv(B, N)
BW = dot(B, grad(W))
i2 = [(W * (NB[i] - BN[i]) + BW * N[i] - T * A[i]).is_zero() for i in range(3)]
print('(I2) W (N.grad B - B.grad N) + (B.grad W) N == T (B x grad F):', i2)
# (I3)
divN = d(N[0], 0) + d(N[1], 1) + d(N[2], 2)
print('(I3) div N == 0:', divN.is_zero(), ' (so W^2 div(N/W) = -N.grad W = -D)')
# (I4)
lhs = W * (dot(A, grad(T)) - dot(B, grad(D)))
rhs = (T * dot(A, grad(W)) - D * BW) * 2
print('(I4) W (A.grad T - B.grad D) == 2 (T A.grad W - D B.grad W):', (lhs - rhs).is_zero(),
      ' (degree %d, %d terms each side)' % (lhs.total_degree(), len(lhs)))
# negative control: the identity is false with the factor 2 replaced by 1
print('negative control (factor 1 instead of 2):', (lhs - (T * dot(A, grad(W)) - D * BW)).is_zero())
print('done %.1fs' % (time.time() - t0))
