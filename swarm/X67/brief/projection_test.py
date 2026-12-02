"""Brief writer's first test for X67: is astra's tangent-projection condition a consequence of a few prolongations?

astra.md, proposal 2: put A = (|g|^2 + Omega^2 |K|^2)/(2w), w = Im(conj(K) g) = W/4 (A = T.curl(u)/2 on the axis,
M126 Thm 3(d)). A constant vector P with P.T = A exists along the curve iff, with the Frenet frame,
P = A T + (A'/kappa) N + (U/tau) b is constant, U = (A'/kappa)' + kappa A, iff R = 0 (one scalar condition).
In X64's phase-quotient coordinates (t = 1/|K|^2, a, c, d, u, v, j; b = a + delta t) we have kappa^2 = 1/t,
tau = (L_A - L_B)/(2i) with L_A = a - 2c, L_B = b - 2d, A = (a b - h_F)/(2 w t), w = i delta/2. The kappa-free
form used here: with Nh = A + t A'' + t' A'/2,
    Rstar = t tau^3 A' + tau Nh' - tau' Nh - tau Nh t'/(2t)    (= tau^2 t^(1/2) R up to a unit).
Rstar is a function on X64's 7-dimensional quotient (it uses levels <= 3 only).

Test: on X64's coordinate slices (seed 64 constants mod 65537, slice seed 401), the first k prolongations
N_1..N_k of Xi_4 cut finitely many points (k = 3 on the (u,v,j) slice: 69 points; k = 4 on the (a,u,v,j) slice:
654). Does Rstar vanish at any of them? Unit ideal after adding Rstar = no point of the slice where the first k
prolongations hold has P.T = A. Positive control: the vdim without Rstar reproduces X64's lengths.
Read-only use of swarm/X64/lane/r4_mod.py and slice_r4.py.
"""
import random
import sys
from pathlib import Path

X64 = Path(__file__).resolve().parents[2] / 'X64' / 'lane'
sys.path.insert(0, str(X64))
from r4_mod import Model, QUOT  # noqa: E402
import slice_r4  # noqa: E402
from slice_r4 import build_slice, singular_run  # noqa: E402
slice_r4.ROOT = Path(__file__).resolve().parent  # Singular temp files here, not in X64's directory
from flint import nmod_mpoly_ctx  # noqa: E402


class Frac:
    """num / x^den with den a nonnegative exponent vector (monomial denominators only)."""

    def __init__(self, model, num, den):
        self.m, self.num, self.den = model, num, tuple(den)

    def _lift(self, D):
        e = tuple(a - b for a, b in zip(D, self.den))
        return self.num * self.m.ctx.term(exp_vec=e)

    def __add__(self, o):
        o = self._coerce(o)
        D = tuple(max(a, b) for a, b in zip(self.den, o.den))
        return Frac(self.m, self._lift(D) + o._lift(D), D)

    def __sub__(self, o):
        return self + self._coerce(o) * (-1)

    def __mul__(self, o):
        o = self._coerce(o)
        return Frac(self.m, self.num * o.num, tuple(a + b for a, b in zip(self.den, o.den)))

    __rmul__ = __mul__

    def _coerce(self, o):
        if isinstance(o, Frac):
            return o
        return Frac(self.m, self.m.ctx.constant(o % self.m.p), (0,) * len(self.den))

    def D(self):
        num, den = self.m.prolong(self.num, self.den)
        return Frac(self.m, num, den)


def rstar(model):
    p, i, h = model.p, model.i, model.params['hF']
    ctx = model.ctx
    t, a, c, d, u, v, j = [Frac(model, g, (0,) * 7) for g in ctx.gens()]
    zero = (0,) * 7
    tinv = Frac(model, ctx.constant(1), (1, 0, 0, 0, 0, 0, 0))
    delta = model.delta
    w = i * delta * pow(2, -1, p) % p          # w = W/4 = i delta / 2
    b = a + t * delta
    A = (a * b - h) * tinv * pow(2 * w, -1, p)
    tau = (d * 2 - c * 2 - t * delta) * pow(2 * i, -1, p)
    A1 = A.D(); A2 = A1.D()
    t1 = t.D(); tau1 = tau.D()
    half = pow(2, -1, p)
    Nh = A + t * A2 + t1 * A1 * half
    Nh1 = Nh.D()
    R = t * tau * tau * tau * A1 + tau * Nh1 - tau1 * Nh - tau * Nh * t1 * tinv * half
    return R


def restrict(model, R, fixed, ring, free, inverted):
    f = R.num.subs(fixed).project_to_context(ring)
    if f:
        exps = f.term_content().degrees()
        f = f // ring.term(exp_vec=tuple(e if s in inverted else 0 for s, e in zip(free, exps)))
    return f


def main():
    model = Model(65537, 64, False)
    R = rstar(model)
    print('params', model.params, 'delta', model.delta, flush=True)
    print('Rstar: terms', len(R.num), 'degree', R.num.total_degree(), 'den', R.den, flush=True)
    # Killing point (stationary): Rstar must vanish there (trivially, all derivatives vanish).
    mk = Model(65537, 64, True)
    Rk = rstar(mk)
    pt = mk.killing_point()
    print('Rstar at the rational Killing control point (expect 0):', int(Rk.num(*pt)), flush=True)
    # A random state: Rstar should not vanish identically.
    rng = random.Random(7)
    pt = [rng.randrange(1, model.p) for _ in QUOT]
    print('Rstar at a random state (expect nonzero):', int(R.num(*pt)), flush=True)
    for free, k in (('uvj', 3), ('auvj', 4)):
        free = list(free)
        rng = random.Random(401)
        point = [rng.randrange(1, model.p) for _ in QUOT]
        fixed, guard, eqs = build_slice(model, free, point, range(1, k + 1))
        ring = nmod_mpoly_ctx.get(tuple(free), modulus=model.p)
        Rs = restrict(model, R, fixed, ring, free, ('t', 'c', 'd'))
        print('slice free', free, 'fixed', fixed, 'k', k, 'Rstar on slice: terms', len(Rs), 'deg', Rs.total_degree(),
              flush=True)
        polys = [eqs[n] for n in range(1, k + 1)]
        ctrl = singular_run(model.p, free, guard, polys, 'std', 600, 2500)
        print('  control N_1..N_%d:' % k, ctrl, flush=True)
        test = singular_run(model.p, free, guard, polys + [Rs], 'std', 600, 2500)
        print('  with Rstar:', test, flush=True)


if __name__ == '__main__':
    main()
