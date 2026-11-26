"""Referee of M101: T1's column identity at s = 0 by a second engine. The M96 referee's engine
(swarm/M96/review/ref_lemma1.py: the system written from its definitions over Q, python-flint; no M40 engine, no
Q-model, no m63lib/m96lib) is loaded unchanged (its code up to its (T1) section) and used here for:

 (a) the odd level-7 kernel element s(Im zeta^7) (stream of a harmonic polynomial odd in y), completed through level 8
     at the invariant background (2-jet h, g, s and the invariant 3-jet a0..a3 symbolic): its stage-8 column must be
     zero and its stage-9 column must be c (2h + s) (x^3yz - xy^3z) plus z-free rows (prediction from the M96 referee's
     check that (2h+s) g(Re zeta^7) + s s(Im zeta^7) is z-free, and g(Re zeta^7) -> -6720 s (x^3yz - xy^3z)). At s = 0
     this is 2c h (e_311 - e_131): with (T1) Z lies in col C at s = 0 wherever h != 0 (M101's T1 claim, coordinate-free).
Why one element suffices: a level-7 odd kernel element with zero stage-8 column completes through level 8, and two
completions differ by an odd level-8 kernel element, whose stage-9 column is z-free ((T1) of 75e0c575, two engines);
so mod the z-free rows its column in M40's basis is a combination of the o7_* columns (M101's T1:
o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 = -1920 h (e_311 - e_131) at s = 0; here 13440 h = -7 x (-1920 h), the factor -7 of
g(Re zeta^7) = -7 x o7_0 found by the M96 referee). (A first version also tried all six odd level-7 elements; those
with a non-zero stage-8 column have no level-8 completion in this engine, so that part was dropped.)
usage (repository root): swarm/sw run M101 swarm/M101/review/ref_s0_columns.py
Written 2026-11-26 by the referee of M101 (Claude Opus 5.5).
"""
import sys, time
src = open('swarm/M96/review/ref_lemma1.py').read()
cut = src.index('# ---------------------------------------------------------------- (T1)')
G = {'__name__': 'ref_lemma1_engine'}
exec(compile(src[:cut], 'swarm/M96/review/ref_lemma1.py', 'exec'), G)
t0 = time.time()
ctx, x, y, z, h, g, s = G['ctx'], G['x'], G['y'], G['z'], G['h'], G['g'], G['s']
ZERO, cst, ReIm, stream, gel, kkel, add = G['ZERO'], G['cst'], G['ReIm'], G['stream'], G['gel'], G['kkel'], G['add']
complete7, dPsi, zeroth, ODD4, ODD5, L8 = G['complete7'], G['dPsi'], G['zeroth'], G['ODD4'], G['ODD5'], G['L8']
allok = True


def chk(label, val):
    global allok
    print('%-110s %s' % (label, val), flush=True)
    allok &= bool(val)


re7, im7 = ReIm(7)
ZT = [m for m in ODD5 if m[2] > 0]
lab = lambda m: '%d%d%d' % m                                           # noqa: E731

# (a)
X = complete7(stream(im7))
c8 = {m: zeroth(c) for m, c in dPsi(*X, 4).items() if not zeroth(c).is_zero()}
c9 = {m: zeroth(c) for m, c in dPsi(*X, 5).items() if not zeroth(c).is_zero()}
print('(a) s(Im zeta^7), completed through level 8 (invariant background, 3-jet symbolic)')
print('    stage 8: %s' % {lab(m): str(c) for m, c in c8.items()})
print('    stage 9, z-type rows: %s' % {lab(m): str(c) for m, c in c9.items() if m[2] > 0})
print('    stage 9, z-free rows: %s' % {lab(m): str(c) for m, c in c9.items() if m[2] == 0})
z9 = {m: c for m, c in c9.items() if m[2] > 0}
want = cst(6720) * (cst(2) * h + s)
chk('(a) stage-8 column zero', not c8)
chk('(a) only odd monomials', all(m in ODD5 for m in c9))
chk('(a) z-type part = 6720 (2h + s) (x^3yz - xy^3z), nothing else on z-type rows',
    set(z9) == {(3, 1, 1), (1, 3, 1)} and (z9[(3, 1, 1)] - want).is_zero() and (z9[(1, 3, 1)] + want).is_zero())

print('\nALL CHECKS PASS' if allok else '\nSOME CHECK FAILED', '(%.1fs)' % (time.time() - t0))
sys.exit(0 if allok else 3)
