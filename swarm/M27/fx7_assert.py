"""Lemma F: machine assertion of the table (iv) of theorem.md against the output of
    fx2_fuchs_sym.py --K 3 --C 2 --NA 7 --tag fx2full      (pickle runs/fx2full_K3_C2_NA7.pkl):
every coefficient used in the proof is compared, as a polynomial in (j, h0, g0, a2, ..., a7), with the displayed formula,
and the SET of unknowns present at each order used is checked (so that no other unknown enters the equations used)."""
import pickle, sys
from flint import fmpq_mpoly_ctx, Ordering
fn = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M27/runs/fx2full_K3_C2_NA7.pkl'
d = pickle.load(open(fn, 'rb'))
rn = d['rn']
R = fmpq_mpoly_ctx.get(rn, Ordering.degrevlex)
G = dict(zip(rn, R.gens()))
j, h, g = G['j'], G['h0'], G['g0']
SIG0, NR0, NI0, SIG1, NR1, NI1, SIG2 = 0, 1, 2, 3, 4, 5, 6
def entry(nm, order):
    e, Ls = d['res'][nm]
    return {ix: R.from_dict(v) for ix, v in Ls[order - e].items()}
ok = True
def check(nm, order, expected, allowed_extra=()):
    """expected: dict unknown -> polynomial; all other unknowns must be absent, except those in allowed_extra"""
    global ok
    L = entry(nm, order)
    for ix, pol in expected.items():
        got = L.get(ix, R.from_dict({}))
        good = (got - pol).is_zero()
        ok &= good
        print('  %-7s [X^(j%+d)] coefficient of unknown %d: %s' % (nm, order, ix, 'OK' if good else 'MISMATCH'))
    extra = [ix for ix in L if ix not in expected and ix not in allowed_extra]
    if extra:
        ok = False
        print('  %-7s [X^(j%+d)]: UNEXPECTED unknowns %s' % (nm, order, extra))
    return L
# R1
check('R1_im', -1, {SIG0: 4 * (16 * h + g) * j})
check('R1_im', 0, {NR0: 8 * (8 * h**2 - 4 * h * g - 1) * (j + 1) * (j + 2), NI0: 4 * (8 * h + g) * (j + 1) * (j + 2),
                   SIG1: 4 * (16 * h + g) * (j + 1)}, allowed_extra=(SIG0,))
# T11_im, T11_re
check('T11_im', -3, {})
check('T11_im', -2, {SIG0: 64 * g * h * j * (j - 1)})
check('T11_re', -3, {})
check('T11_re', -2, {SIG0: 16 * g * (64 * h**2 - 8 * h * g - 1) * j * (j - 1), NR0: 32 * g * h * j * (j - 1) * (j + 1) * (j + 2)})
check('T11_re', -1, {NI0: -8 * g * j * (j + 1) * (j + 2) * (4 * j * h**2 - 52 * h**2 + 5 * h * g + 1),
                     SIG1: 16 * g * (64 * h**2 - 8 * h * g - 1) * j * (j + 1), NR1: 32 * g * h * j * (j + 1) * (j + 2) * (j + 3)},
      allowed_extra=(SIG0, NR0))
# D11_im
check('D11_im', -3, {SIG0: -64 * g * h * j * (j - 1) * (j - 2)})
check('D11_im', -2, {NR0: -8 * g * (24 * h**2 - 3 * h * g - 1) * (j - 1) * j * (j + 1) * (j + 2),
                     NI0: -32 * g * h * (j - 1) * j * (j + 1) * (j + 2), SIG1: -64 * g * h * (j - 1) * j * (j + 1)},
      allowed_extra=(SIG0,))
# D11_re (not used in the proof, recorded)
check('D11_re', -2, {NR0: 32 * g * h * j * (j - 1) * (j + 1) * (j + 2)}, allowed_extra=(SIG0,))
# the two specialisations used when h0 = 0
ih = rn.index('h0')
def at_h0(pol):
    return R.from_dict({m: c for m, c in pol.to_dict().items() if m[ih] == 0})
L = entry('T11_re', -1)
good = (at_h0(L[NI0]) - (-8 * g * j * (j + 1) * (j + 2))).is_zero() and (at_h0(L[SIG1]) - (-16 * g * j * (j + 1))).is_zero() and at_h0(L[NR1]).is_zero()
ok &= good; print('  T11_re  [X^(j-1)] at h0 = 0: n_i and sig_1 coefficients, no n\' term:', 'OK' if good else 'MISMATCH')
L = entry('D11_im', -2)
good = (at_h0(L[NR0]) - 8 * g * (j - 1) * j * (j + 1) * (j + 2)).is_zero() and at_h0(L[NI0]).is_zero() and at_h0(L[SIG1]).is_zero()
ok &= good; print('  D11_im  [X^(j-2)] at h0 = 0: n_r coefficient 8 g0 (j-1)j(j+1)(j+2), no n_i, sig_1:', 'OK' if good else 'MISMATCH')
# independence of the a_i: the checked coefficients equal polynomials in (j, h0, g0) only (true by the equalities above)
print('ALL OK: the table (iv) of Lemma F is confirmed (all a_i symbolic)' if ok else 'FAILED')
