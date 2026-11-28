"""M113: the definitions of ~/Code/astra-AX0/STATEMENT.md (swarm/M113/stmt.py, written from the statement)
against the project's engine for (AX0) (model J: X29's InvariantModel on X13/X12's assembly, M22's and M34's target
functions), exactly over Q.

  A  the equations: for random invariant rational jets (chi, u) (all levels random, not in normal form), every row of
     the engine's stage-L system equals the coefficient of stage_residuals(); the coefficients with no engine row vanish
  B  the spaces: the engine's invariant columns are a basis of P_L x V_{L-1} level by level (parity, harmonicity,
     dimension counted independently)
  C  normal form: the level <= 2 data are forced by (N1)-(N3), the stage-2 equations and (h, s, r); W(0) = 4 (h - r)
     on stage-3 jets (symbolic in the kernel coordinates), so (N4) <=> r = h, the engine's second jet (0, h, 1, h, 2s - h)
  D  g_1, W along the line and the five targets against the engine's (dyG_series, u2_coords, line_condition, ucol),
     as polynomial identities in the kernel coordinates (h, s fixed rationals, several values incl. h = 0, s = 0)
usage: swarm/sw run M113 swarm/M113/compare.py [A B C D]
"""
import sys, random, json, time
from fractions import Fraction
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22'); sys.path.insert(0, 'swarm/M113')
import numpy as np
from flint import fmpq
from inv_model import InvariantModel                 # the engine (model J)
from line_model import line_condition, u2_coords, ucol
from wline_model import dyG_series
import stmt
from stmt import Rat

random.seed(113)
FAIL = []


def rnd():
    return Fraction(random.randint(-9, 9), random.randint(1, 5))


def fr(c):
    """flint fmpq / constant mpoly -> Fraction"""
    if hasattr(c, 'is_constant'):
        assert c.is_constant(), c
        c = c.coefficient(0) if len(c) else fmpq(0)
    return Fraction(int(c.p), int(c.q))


class MP:
    """coefficients in the engine's fmpq_mpoly context"""
    def __init__(self, ctx):
        self.ctx = ctx; self.zero = ctx.constant(0); self.one = ctx.constant(1)

    def c(self, q):
        q = Fraction(q); return self.ctx.constant(fmpq(q.numerator, q.denominator))

    @staticmethod
    def iszero(v):
        return v == 0


def jet_from_engine(M, X, K, maxlev):
    """(chi, u) polynomials from the engine's column vector X (labels only: column = harmonic polynomial with one free
    monomial (z-exponent <= 1) equal to 1, or one monomial coefficient of u); harmonic extension by stmt's own code."""
    S = M.S; R = S.R; free = R.harmonic_basis()[2]
    chifree = {}; u = [{}, {}, {}]
    for j, col in enumerate(S.cols):
        if col[1] > maxlev or not M.cm[j] or X[j] == 0:
            continue
        if col[0] == 'chi':
            m = tuple(free[col[2]]); chifree[m] = chifree.get(m, K.zero) + X[j]
        else:
            m = tuple(R.mons[col[3]]); u[col[2]][m] = u[col[2]].get(m, K.zero) + X[j]
    return stmt.harmonic_extension(chifree, K), u


def check(name, ok, info=''):
    print('%-6s %s %s' % ('OK' if ok else 'FAIL', name, info), flush=True)
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- A: the equations
def test_A():
    for L in range(2, 11):
        for trial in range(3 if L <= 8 else 1):
            M = InvariantModel(L, ['0', '1', '1', '1', '1'])
            C = M.ctx; S = M.S
            vals = {}
            for j in range(S.nunk):
                if M.cm[j]:
                    v = rnd(); vals[j] = v; M.X[j] = C.constant(fmpq(v.numerator, v.denominator))
                else:
                    assert M.X[j] == 0
            Xf = [vals.get(j, Fraction(0)) for j in range(S.nunk)]
            chi, u = jet_from_engine(M, Xf, Rat, L)
            mine = stmt.stage_residuals(chi, u, L, Rat)
            used = set(); nrows = 0; bad = 0
            for lev in range(1, L + 1):
                inds = np.flatnonzero((S.rowlev == lev) & M.rm)
                b = M.residual(lev)
                for i, r in enumerate(inds):
                    name, rl, comp, mi = S.rows[r]
                    key = (name, comp, tuple(S.R.mons[mi]))
                    used.add(key); nrows += 1
                    if fr(b[i]) != mine.get(key, Fraction(0)):
                        bad += 1
            extra = [k for k, v in mine.items() if k not in used and v != 0]
            check('A L=%d trial %d' % (L, trial), bad == 0 and not extra,
                  '(%d engine rows equal, %d nonzero coefficients without an engine row)' % (nrows - bad, len(extra)))


# ---------------------------------------------------------------- B: the spaces
def test_B():
    for L in range(1, 11):
        M = InvariantModel(max(L, 2), ['0', '1', '1', '1', '1']); S = M.S; R = S.R; free = R.harmonic_basis()[2]
        ok = True
        for lev in range(1, L + 1):
            nchi = nu = 0
            for j, col in enumerate(S.cols):
                if col[1] != lev or not M.cm[j]:
                    continue
                if col[0] == 'chi':
                    P = stmt.harmonic_extension({tuple(free[col[2]]): Fraction(1)}, Rat)
                    ok &= not stmt.nonzero_items(stmt.lap(P), Rat) and stmt.odd_ok(P) and stmt.deg(P) == lev
                    nchi += 1
                else:
                    m = tuple(R.mons[col[3]])
                    ok &= ((m[1] + m[2]) % 2 == (1 if col[2] == 0 else 0)) and sum(m) == lev - 1
                    nu += 1
            # independent dimension counts: odd harmonic polynomials of degree n <-> free monomials (c <= 1) with b + c
            # odd (the harmonic extension keeps b + c mod 2); invariant u of degree n - 1: monomials with the parity
            n = lev
            dchi = sum(1 for a in range(n + 1) for b in range(n + 1 - a) for c in (0, 1) if a + b + c == n and (b + c) % 2)
            du = sum(1 for comp in range(3) for a in range(n) for b in range(n - a)
                     for c in [n - 1 - a - b] if (b + c) % 2 == (1 if comp == 0 else 0))
            ok &= (nchi, nu) == (dchi, du)
        check('B L=%d' % L, ok)


# ---------------------------------------------------------------- C: normal form at levels <= 2, and W(0)
def test_C():
    import sympy as sp
    # general invariant chi of degree <= 2, u of degree <= 1 (the parities of 4.1)
    cy, cz, cxy, cxz, py, pz, q0, qx, w0, wx = sp.symbols('cy cz cxy cxz py pz q0 qx w0 wx')

    class SK:
        zero = sp.Integer(0); one = sp.Integer(1)
        c = staticmethod(lambda q: sp.Rational(q.numerator, q.denominator))
        iszero = staticmethod(lambda v: sp.expand(v) == 0)
    chi = {(0, 1, 0): cy, (0, 0, 1): cz, (1, 1, 0): cxy, (1, 0, 1): cxz}
    u = [{(0, 1, 0): py, (0, 0, 1): pz}, {(0, 0, 0): q0, (1, 0, 0): qx}, {(0, 0, 0): w0, (1, 0, 0): wx}]
    assert not stmt.check_spaces(chi, u, 2, SK)
    eqs = [sp.expand(v) for v in stmt.stage_residuals(chi, u, 2, SK).values()]
    h, s = sp.symbols('h s')
    nf = [cy, cz - 1, cxz - 1, q0, w0 - 1, cxy - h, (py + qx) / 2 - s]
    sol = sp.solve([e for e in eqs if e != 0] + nf, [cy, cz, cxy, cxz, pz, q0, w0, wx, qx], dict=True)
    print('   level <= 2 under (N1)-(N3), stage 2, h, s (r = py free):', sol)
    ok = len(sol) == 1 and sol[0] == {cy: 0, cz: 1, cxy: h, cxz: 1, pz: 1, q0: 0, w0: 1, wx: -1, qx: 2 * s - py}
    check('C level <= 2 forced (r = d_y u_x(0) the only free datum besides h, s)', ok)
    # W(0) = 4 (h - r) on stage-3 jets: engine with a = 0, k = 1 and r, t, h random, kernel coordinates symbolic
    for trial in range(4):
        h0, r0, t0 = rnd(), rnd(), rnd()
        M = InvariantModel(4, ['0', str(h0), '1', str(r0), str(t0)])
        for lev in (1, 2):
            assert not any(M.residual(lev))
        M.step(3, False)
        K = MP(M.ctx)
        chi, u = jet_from_engine(M, M.X, K, 3)
        W0 = stmt.at0(stmt.W_poly(chi, K, 0), K)
        nf = stmt.normal_form(chi, u, K)
        hh, ss, _ = stmt.parameters(chi, u, K)
        ok = (W0 == K.c(4 * (h0 - r0)) and all(v == 0 for k, v in nf.items() if not k.startswith('N4'))
              and hh == K.c(h0) and ss == K.c((r0 + t0) / 2) and not M.eqs)
        check('C W(0) = 4(h - r) on stage-3 jets, (h, r, t) = (%s, %s, %s)' % (h0, r0, t0), ok, 'W(0) = %s' % W0)


# ---------------------------------------------------------------- D: g_1, W along the line, targets
def in_span(vs, eqs, ctx):
    """every polynomial in vs is a Q-linear combination of the polynomials eqs (exact rank test)"""
    from flint import fmpq_mat
    if not vs:
        return True
    if not eqs:
        return False
    mons = sorted(set().union(*(set(e.to_dict()) for e in list(eqs) + list(vs))))
    A = [[e.to_dict().get(m, 0) for m in mons] for e in eqs]
    r0 = fmpq_mat(A).rank()
    return fmpq_mat(A + [[v.to_dict().get(m, 0) for m in mons] for v in vs]).rank() == r0


def test_D():
    for (h0, s0) in [(rnd(), rnd()), (rnd(), rnd()), (Fraction(0), rnd()), (Fraction(5, 3), Fraction(0)),
                     (Fraction(0), Fraction(0))]:
        L = 6
        M = InvariantModel(L, ['0', str(h0), '1', str(h0), str(2 * s0 - h0)])
        for lev in (1, 2):
            assert not any(M.residual(lev))
        eng = {}
        for lev in range(3, 6):
            M.step(lev, False)
            # the engine's quantities, read as M34's drivers read them (after the step of their level)
            if lev == 3:
                u2 = u2_coords(M)
                eng['ay'] = u2['ux_110']; eng['az'] = u2['ux_101']; eng['s1'] = line_condition(M, 3)
            if lev == 4:
                eng['uy3'] = M.X[ucol(M, 4, 1, (3, 0, 0))]; eng['uz3'] = M.X[ucol(M, 4, 2, (3, 0, 0))]
                eng['g1'] = dyG_series(M, 1)[1]
        # later constant eliminations substitute into X: re-read everything from the final X
        u2 = u2_coords(M)
        eng = dict(ay=u2['ux_110'], az=u2['ux_101'], s1=line_condition(M, 3), uy3=M.X[ucol(M, 4, 1, (3, 0, 0))],
                   uz3=M.X[ucol(M, 4, 2, (3, 0, 0))], g1=dyG_series(M, 1)[1])
        K = MP(M.ctx)
        chi, u = jet_from_engine(M, M.X, K, 5)
        bad = stmt.check_spaces(chi, u, 5, K)
        nf = stmt.normal_form(chi, u, K)
        hh, ss, g1 = stmt.parameters(chi, u, K)
        Wl = stmt.W_line(chi, K, 1)
        T = stmt.targets(chi, u, K)
        mx = stmt.mixed(chi, u, K)
        res = stmt.stage_residuals(chi, u, 5, K)
        h_, s_ = K.c(h0), K.c(s0)
        rel = {
            'stage-5 equations: zero, or in the Q-span of the engine\'s remaining equations (%d)' % len(M.eqs):
                in_span([v for v in res.values() if v != 0], M.eqs, M.ctx),
            'spaces': not bad,
            '(N1)-(N4)': all(v == 0 for v in nf.values()),
            'h, s': hh == h_ and ss == s_,
            'g_1 = engine dyG_series[1]': g1 == eng['g1'],
            'W(x,0,0) = 2 g_1 x + O(x^2)': Wl[0] == 0 and Wl[1] == 2 * g1,
            'alpha_y, alpha_z, [x]varsigma_M34 = engine ay, az, s1': mx['alpha_y'] == eng['ay'] and mx['alpha_z'] == eng['az'] and mx['vsig_x1'] == eng['s1'],
            "varsigma'(0) = s + s1/2": T['varsigma_1'] == s_ + eng['s1'] * K.c(Fraction(1, 2)),
            "u_y''(0) = s1 - ay": T['uy2'] == eng['s1'] - eng['ay'],
            "u_z''(0) = -az - 2 h s": T['uz2'] == -eng['az'] - 2 * h_ * s_,
            "u_y'''(0), u_z'''(0) = 6 uy3, 6 uz3": T['uy3'] == 6 * eng['uy3'] and T['uz3'] == 6 * eng['uz3'],
        }
        for k, v in rel.items():
            check('D (h, s) = (%s, %s): %s' % (h0, s0, k), v)
        print('   g_1 = %s' % g1)
        print('   targets: ' + '; '.join('%s = %s' % (k, v) for k, v in T.items()))


# ---------------------------------------------------------------- E: exact jets in J_L(h, 0, g_1) (the symmetric family)
def test_E(Ls=(6, 8, 10)):
    """Engine at s = 0 with every u kernel coordinate of level >= 3 set to 0 and the chi kernel coordinate of each
    level a random rational (M34 Sec. 4: on its slices these are the stage-9 jets with s = 0): the engine's
    compatibility equations must vanish, and stmt must find a stage-L jet in normal form with parameters (h, 0, g_1),
    g_1 != 0, and the five targets 0."""
    for L in Ls:
        for h0 in (Fraction(0), rnd(), rnd()):
            M = InvariantModel(L, ['0', str(h0), '1', str(h0), str(-h0)])
            C = M.ctx
            for lev in (1, 2):
                assert not any(M.residual(lev))
            okeqs = True
            for lev in range(3, L + 1):
                M.step(lev, False)
                sub = list(C.gens())
                for d in M.kernel_coordinates[lev]:
                    j = M.names.index(d['name'])
                    v = rnd() if d['descriptor'][0] == 'chi' else Fraction(0)
                    sub[j] = C.constant(fmpq(v.numerator, v.denominator))
                M.X = [f.compose(*sub) if f != 0 and not f.is_constant() else f for f in M.X]
                M.eqs = [e.compose(*sub) for e in M.eqs]
                okeqs &= all(e == 0 for e in M.eqs)
                M.eqs = []
            Xf = [fr(f) if f != 0 else Fraction(0) for f in M.X]
            chi, u = jet_from_engine(M, Xf, Rat, L)
            bad = stmt.check_spaces(chi, u, L, Rat)
            res = stmt.stage_residuals(chi, u, L, Rat)
            nf = stmt.normal_form(chi, u, Rat)
            hh, ss, g1 = stmt.parameters(chi, u, Rat)
            Wl = stmt.W_line(chi, Rat, 1)
            T = stmt.targets(chi, u, Rat)
            ok = (okeqs and not bad and all(v == 0 for v in res.values()) and all(v == 0 for v in nf.values())
                  and hh == h0 and ss == 0 and g1 != 0 and Wl == [0, 2 * g1] and all(v == 0 for v in T.values()))
            check('E L=%d h=%s: an exact jet in J_L(h, 0, g_1), targets 0' % (L, h0), ok,
                  '(engine equations zero: %s; spaces %s; g_1 = %s; %d coefficients of the stage-L equations checked)'
                  % (okeqs, bad or 'ok', g1, len(res)))


# ---------------------------------------------------------------- C2, D2: the same with h, s (and r, t) symbolic
def test_C2():
    """W(0) = 4 (h - r) and (N1)-(N3), h, s on stage-3 jets, with (h, r, t) symbolic (a = 0, k = 1)."""
    sys.path.insert(0, 'swarm/M48')
    from j48 import ParModel
    M = ParModel(4, ['0', '0', '1', '0', '0'], free2=True, unit_k=True); M.quiet = True
    names = list(M.names); C = M.ctx
    ih, ir, it = names.index('h'), names.index('r'), names.index('t')
    M.par_idx = [ih, ir, it]
    for lev in (1, 2):
        assert not any(M.residual(lev))
    M.step(3, False)
    K = MP(C)
    chi, u = jet_from_engine(M, M.X, K, 3)
    W0 = stmt.at0(stmt.W_poly(chi, K, 0), K)
    nf = stmt.normal_form(chi, u, K)
    hh, ss, _ = stmt.parameters(chi, u, K)
    g = C.gens()
    ok = (W0 == 4 * (g[ih] - g[ir]) and all(v == 0 for k, v in nf.items() if not k.startswith('N4'))
          and hh == g[ih] and 2 * ss == g[ir] + g[it] and not M.eqs and not stmt.check_spaces(chi, u, 3, K)
          and all(v == 0 for v in stmt.stage_residuals(chi, u, 3, K).values()))
    check('C2 symbolic (h, r, t): stage-3 jets, (N1)-(N3), W(0) = 4(h - r), s = (r + t)/2', ok, 'W(0) = %s' % W0)


def test_D2(L=6):
    """test D with h, s symbolic (M34's / M48's driver: omega = h - s, so r = h, t = 2s - h), levels 3..L-1 solved."""
    sys.path.insert(0, 'swarm/M48')
    from j48 import ParModel
    M = ParModel(L, ['0', '0', '1', '0', '0'], free2=True, unit_k=True, strain_coords=True); M.quiet = True
    C = M.ctx; names = list(M.names)
    ih, is_, io = names.index('h'), names.index('s'), names.index('omega')
    g = list(C.gens()); sub = list(g); sub[io] = g[ih] - g[is_]
    M.X = [f.compose(*sub) if f else f for f in M.X]
    M.par_idx = [ih, is_, io]
    for lev in (1, 2):
        assert not any(M.residual(lev))
    for lev in range(3, L):
        M.step(lev, False)
    u2 = u2_coords(M)
    eng = dict(ay=u2['ux_110'], az=u2['ux_101'], s1=line_condition(M, 3), uy3=M.X[ucol(M, 4, 1, (3, 0, 0))],
               uz3=M.X[ucol(M, 4, 2, (3, 0, 0))], g1=dyG_series(M, 1)[1])
    K = MP(C)
    chi, u = jet_from_engine(M, M.X, K, L - 1)
    nf = stmt.normal_form(chi, u, K)
    hh, ss, g1 = stmt.parameters(chi, u, K)
    Wl = stmt.W_line(chi, K, 1)
    T = stmt.targets(chi, u, K)
    mx = stmt.mixed(chi, u, K)
    res = stmt.stage_residuals(chi, u, L - 1, K)
    h_, s_ = g[ih], g[is_]
    half = K.c(Fraction(1, 2))
    rel = {
        'stage-%d equations: zero or in the span of the remaining engine equations (%d)' % (L - 1, len(M.eqs)):
            in_span([v for v in res.values() if v != 0], M.eqs, C),
        'spaces': not stmt.check_spaces(chi, u, L - 1, K),
        '(N1)-(N4)': all(v == 0 for v in nf.values()),
        'h, s': hh == h_ and ss == s_,
        'g_1 = engine dyG_series[1]': g1 == eng['g1'],
        'W(x,0,0) = 2 g_1 x + O(x^2)': Wl[0] == 0 and Wl[1] == 2 * g1,
        'alpha_y, alpha_z, [x]varsigma_M34 = engine ay, az, s1': mx['alpha_y'] == eng['ay'] and mx['alpha_z'] == eng['az'] and mx['vsig_x1'] == eng['s1'],
        "varsigma'(0) = s + (alpha_y + u_y''(0))/2": T['varsigma_1'] == s_ + (mx['alpha_y'] + T['uy2']) * half,
        "u_y''(0) = s1 - ay": T['uy2'] == eng['s1'] - eng['ay'],
        "u_z''(0) = -az - 2 h s": T['uz2'] == -eng['az'] - 2 * h_ * s_,
        "u_y'''(0), u_z'''(0) = 6 uy3, 6 uz3": T['uy3'] == 6 * eng['uy3'] and T['uz3'] == 6 * eng['uz3'],
    }
    for k, v in rel.items():
        check('D2 symbolic (h, s): %s' % k, v)
    print('   g_1 = %s' % g1)
    for k, v in T.items():
        print('   %s = %s' % (k, str(v)[:200]))


if __name__ == '__main__':
    which = sys.argv[1:] or ['A', 'B', 'C', 'C2', 'D', 'D2', 'E']
    t0 = time.time()
    for w in which:
        print('==== test', w, flush=True)
        globals()['test_' + w]()
    print('FAILURES:', FAIL or 'none', '(%.0f s)' % (time.time() - t0))
    sys.exit(3 if FAIL else 0)
