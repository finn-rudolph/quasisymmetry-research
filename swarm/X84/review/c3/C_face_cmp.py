"""fork C: own face ideals from the C_face pickles (own chart, referee rows), and comparison with the lane's angular
polynomials (the only lane import, for (b)).
(a) leading coefficients -> lane's scaled residues by the face dictionary; unit monomial factors stripped; the cores
    must involve only the face unknowns; Groebner basis over Q (Singular, fail closed) with the units inverted.
(b) non-derivative rows: my leading coefficient / lane angular polynomial on the face must be a unit monomial.
Usage: C_face_cmp.py <face>"""
import pickle
import sys
from pathlib import Path
import sympy as s
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from qslib import singular as sg

W, a, j, f, K, v, kt = s.symbols('W a j f K v kt')
FACES = {
    # name: (pickle, substitutions in order, unknowns, guard, lane face, lane o)
    'Adom_p5': ('C_face_1_3_5_general.pkl', [('w', 'c*X*W')], [W], 1, {'a': 1, 'l': 0, 'f': 0, 'j': 0}, '4+w4'),
    'Ae_tie_p4': ('C_face_1_2_4_general.pkl', [('w', 'c*X*W'), ('V', 'j*X**2')], [W, j], j,
                  {'a': 1, 'l': 0, 'f': 0}, '4+w4'),
    'edom_p3': ('C_face_2_2_6_general.pkl', [('V', 'v**2'), ('w', 'c*v*W')], [W], 1,
                {'j': 1, 'a': 0, 'l': 0, 'f': 0}, '4+w4'),
    'Le_tie_p2': ('C_face_2_1_4_general.pkl', [('w', 'W'), ('V', 'j/c**2')], [W, j], j,
                  {'a': 0, 'l': 1, 'f': 0}, '4+w4'),
    'triple_p2': ('C_face_1_1_2_general.pkl', [('w', 'W'), ('X', 'a/c'), ('V', 'j/c**2'),
                  ('lFG', '(K0-(4+w4)*omG)/2'), ('K0', '-K*w4/c'), ('w4', '-j*f/a**2')], [W, a, j, f, K], a * j * f,
                  {'l': 1}, '4-j*f/a**2'),
    'Adom_p3_o4': ('C_face_1_2_3_omF4.pkl', [('w', 'c*X*W')], [W], 1, {'a': 1, 'l': 0, 'f': 0, 'j': 0}, '4'),
    'Ae_tie_p4_o4': ('C_face_1_2_4_omF4.pkl', [('w', 'c*X*W'), ('V', 'j*X**2')], [W, j], j,
                     {'a': 1, 'l': 0, 'f': 0}, '4'),
    'edom_p3_o4': ('C_face_2_2_6_omF4.pkl', [('V', 'v**2'), ('w', 'c*v*W')], [W], 1,
                   {'j': 1, 'a': 0, 'l': 0, 'f': 0}, '4'),
    'triple_p2_o4': ('C_face_1_1_2_omF4.pkl', [('w', 'W'), ('X', 'a/c'), ('V', 'j/c**2')], [W, a, j, s.Symbol('c')],
                     a * j * s.Symbol('c'), {'l': 1, 'f': 0}, '4'),
}


def main(face):
    pk, subs, unk, guard, lface, lo = FACES[face]
    dat = pickle.load(open(HERE / pk, 'rb'))
    loc = {n: s.Symbol(n) for n in dat['names']}
    for u in ['c', 'd', 'V', 'X', 'w4', 'S1', 'S2']:
        loc['i' + u] = 1 / s.Symbol(u)
    loc.update({'W': W, 'a': a, 'j': j, 'f': f, 'K': K, 'v': v, 'K0': s.Symbol('K0')})
    leads, cores = {}, {}
    for k, (first, ls, ns) in dat['rows'].items():
        e = s.sympify(ls.replace('^', '**'), locals=loc)
        for var, val in subs:
            e = e.subs(loc.get(var, s.Symbol(var)), s.sympify(val, locals=loc))
        e = s.factor(s.together(e))
        leads[k] = e
        num = s.numer(e)
        fl = s.factor_list(num)
        core = s.Mul(*[fa**m for fa, m in fl[1] if not (fa.is_Symbol and fa not in unk[:1])])
        # drop pure powers of non-zero face unknowns (guarded units) and of the chart units
        core = s.Mul(*[fa**m for fa, m in s.factor_list(core)[1]
                       if not (fa.is_Symbol and (fa in (a, j, f, s.Symbol('c'), v) or fa not in unk))])
        other = core.free_symbols - set(unk)
        cores[k] = core
        print(k, 'order', first, 'core', core if len(str(core)) < 300 else str(core)[:300] + '...',
              '| other symbols', sorted(map(str, other)), flush=True)
    polys = [c for c in cores.values() if c != 0 and c.free_symbols]
    bad = [k for k, c in cores.items() if c.free_symbols - set(unk)]
    if bad:
        print('cores with symbols outside the face unknowns:', bad, flush=True)
    names = [str(u) for u in unk] + ['zz']
    zz = s.Symbol('zz')
    pol = [s.Poly(c, *unk, zz).clear_denoms()[1].primitive()[1].as_expr() for c in polys if not (c.free_symbols - set(unk))]
    pol.append(s.expand(guard * zz - 1))
    body = [sg.ring(0, names), sg.ideal(pol, names), 'option(redSB); ideal G=std(I);',
            sg.emit('basis', 'G'), sg.emit('dim', 'dim(G)')]
    if 'nogb' in sys.argv:
        print('(a) skipped (nogb)', flush=True)
    else:
      ret = sg.run('\n'.join(body), timeout=600, max_rss_gb=0.8)
      if not ret.ok:
        print('unfinished', ret.reason, flush=True)
        raise SystemExit(3)
      print('(a) own face ideal over Q, units inverted: dim', ret.values['dim'], 'basis', ret.values['basis'][:500],
          flush=True)
    sys.path.insert(0, str(HERE.parents[1]))
    from angular_system import angular, w as lw, a as la, l as ll, f as lf, j as lj, o as lo_, K as lK
    ang = angular('review', 5, 2)
    lmap = {'w': lw, 'a': la, 'l': ll, 'f': lf, 'j': lj}
    pairs = {'H30': 'H', 'W30': 'W', 'H41': 'B', 'H42': 'B2', 'H40': 'J', 'Tz': 'Z'}
    for mine, lane in pairs.items():
        if mine not in leads:
            continue
        lp = ang[lane].subs({lmap[k]: vv for k, vv in lface.items()}, simultaneous=True)
        lp = lp.subs({lw: W, la: a, lj: j, lf: f, lK: K}, simultaneous=True)
        lp = lp.subs(lo_, s.sympify(lo, locals=loc))
        r = s.factor(s.together(leads[mine] / lp)) if lp != 0 else None
        ok = r is not None and not (r.free_symbols & {W}) and all(fa.is_Symbol or fa.is_Number for fa in
                                                                  s.Mul.make_args(s.factor(r)) for fa in [fa.as_base_exp()[0]])
        print('(b)', mine, '/', lane, '=', r, '| unit monomial:', ok, flush=True)
    print('complete', flush=True)


if __name__ == '__main__':
    main(sys.argv[1])
