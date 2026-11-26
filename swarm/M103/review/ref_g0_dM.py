"""Referee of M103 (short referee of the prior-art check): Lemma 2 (ii) of M96 for the new free direction at g = 0, by
the M96 referee's engine (swarm/M96/review/ref_lemma1.py: the system written from its definitions over Q,
python-flint; no M40 engine, no Q-model), loaded unchanged up to its (T1) section, as the M101 referee did.

At g = 0 the free family gains a level-7 direction (M94's k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3 in M40's coordinates; in
coordinate-free form the stream s(x^7) completed through level 8: ref_g0_cge2.py (F7)). Lemma 2 (ii) at g = 0 needs
the odd system M to move along it only by columns in Z = span(e_500, e_320, e_140, e_311 - e_131). Checked here, with
the background of ref_lemma1.py (2-jet h, g, s with P, u11; invariant 3-jet a0..a3; odd 3-jet b0..b3; first order in
the odd coordinates) and g symbolic:
  (a) s(x^7) completed through level 8: the part of its stage-8 and stage-9 odd columns linear in P, u11, b0..b3 (the
      derivative of M along the direction; level-7 directions meet no odd coordinate of level >= 4 in stages <= 9 by
      degree) is zero on stage 8 and on the z-type rows of stage 9, at every g;
  (b) its even stage-9 column at the invariant background: z-type part -210 g x^4 z (584ee5f0 at L = 9, SB), so it is
      a family direction exactly at g = 0 (its z-free part is filled by a level-8 stream, which has no odd derivative:
      ref_lemma1.py (T3));
  (c) control: the same test applied to kk(Re zeta^7) at level 8 and to X7 reproduces ref_lemma1.py's (T3) verdicts.
usage (repository root): swarm/sw run M103 swarm/M103/review/ref_g0_dM.py      (about 1 s)
Written 2026-11-26 by the short referee of M103 (Claude Opus 5.5).
"""
import sys, time
src = open('swarm/M96/review/ref_lemma1.py').read()
cut = src.index('# ---------------------------------------------------------------- (T1)')
G = {'__name__': 'ref_lemma1_engine'}
exec(compile(src[:cut], 'swarm/M96/review/ref_lemma1.py', 'exec'), G)
t0 = time.time()
x, y, z, h, g, s = G['x'], G['y'], G['z'], G['h'], G['g'], G['s']
ZERO, cst, ReIm, stream, gel, kkel, add = G['ZERO'], G['cst'], G['ReIm'], G['stream'], G['gel'], G['kkel'], G['add']
complete7, dPsi, zeroth, oddpart, ODD4, ODD5, mons = (G[k] for k in ('complete7', 'dPsi', 'zeroth', 'oddpart', 'ODD4',
                                                                    'ODD5', 'mons'))
allok = True
oddvars = ['P', 'U', 'b0', 'b1', 'b2', 'b3']
lab = lambda m: '%d%d%d' % m                                           # noqa: E731


def chk(label, val):
    global allok
    print('%-112s %s' % (label, val), flush=True)
    allok &= bool(val)


def dM(el):
    out = {}
    for st, k, rows in ((8, 4, ODD4), (9, 5, ODD5)):
        col = dPsi(*el, k)
        for v in oddvars:
            for m in rows:
                c = oddpart(col.get(m, ZERO), v)
                if not c.is_zero():
                    out.setdefault(v, {})[(st, m)] = c
    return out


def show(nm, d):
    for v, rr in d.items():
        print('   %-14s d/d%-3s: %s' % (nm, v, {'%d:%s' % (st, lab(m)): str(c) for (st, m), c in rr.items()}))


EVEN5 = [m for m in mons(5) if (m[1] + m[2]) % 2 == 1]
K0 = complete7(stream(x ** 7))
d = dM(K0)
show('s(x^7)', d)
chk('(a) s(x^7) completed: no odd derivative on stage 8', all(st == 9 for v in d for (st, m) in d[v]))
chk('(a) s(x^7) completed: no odd derivative on the z-type rows of stage 9 (so its columns lie in span(e500, e320, '
    'e140) inside Z), every g', all(m[2] == 0 for v in d for (st, m) in d[v]))
ev = {m: zeroth(c) for m, c in dPsi(*K0, 5).items() if m in EVEN5}
evz = {lab(m): str(c) for m, c in ev.items() if m[2] > 0 and not c.is_zero()}
print('   s(x^7) even stage-9 column, z-type rows (invariant background): %s' % evz)
chk('(b) z-type part = -210 g x^4 z: vanishes exactly at g = 0', evz == {'401': '-210*g'})
re7, im7 = ReIm(7)
dk = dM(kkel(re7))
chk('(c) control: kk(Re zeta^7) moves M on z-free rows only (ref_lemma1 (T3))',
    set(dk) == {'P', 'U'} and all(m[2] == 0 for v in dk for (st, m) in dk[v]))
dX = dM(complete7(add((cst(2) * h + s, gel(im7)), (-s, stream(re7)))))
zX = {(v, m) for v in dX for (st, m) in dX[v] if m[2] > 0}
chk('(c) control: X7 moves M on z-type rows only at 311, 131 in columns P, u11 (ref_lemma1 (T3))',
    zX == {('P', (3, 1, 1)), ('P', (1, 3, 1)), ('U', (3, 1, 1)), ('U', (1, 3, 1))})
print('\nALL CHECKS PASS' if allok else '\nSOME CHECK FAILED', '(%.1fs)' % (time.time() - t0))
sys.exit(0 if allok else 3)
