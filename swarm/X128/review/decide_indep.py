"""Referee's independent decision of every leaf, from my faces (faces.json), by elimination in Singular.

No cofactor, division record or sign proof of the certificates is used.

For each leaf: J = (faces, mode equations) + (w * prod(nonzero) - 1), in Q[X, L, P, constants, w, free exponents].
Nonzero elements, each justified here: dl, hF (hypothesis); per mode the boundary coefficients that are
actual leading coefficients (X, L, P as listed in result.md s3, P only if my FM shows q > 0 on the cell,
X in iiX only if m > -1 on the cell); and every strict constraint form of the cell (positive there).
 - exclusion: E = J eliminated to the free exponents.  E = (1) excludes the leaf for all constants.
   Otherwise E's generators are printed, factored, for the sign analysis (done in signs.py).
 - conclusion: each target T of the frozen cell lies in the radical of J (1 in J + (1 - y T)).
"""
import json, sys, time
from pathlib import Path
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fan_indep import parse, feasible, lin, SYM, CONSTS
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from qslib import singular

HERE = Path(__file__).resolve().parent
m, b, q, X, L, P = (SYM[k] for k in 'mbqXLP')

TARGETS = {
    'bounded': ['X^2 - hF', '(L - X)*(L - 2*X)'],
    'wall': ['X^2 - hF', '(L - 2*X)*(3*L - 4*X)', '(L - 2*X)*(P^2 - 4)'],
    'iiX': ['X - 2*hF*L'],
    'iiiBound': ['L + 2*X', '(9*X^2 + 1)*(583*X^2 - 5)'],
    'iiiWall': ['L + 2*X', '57904*X^2 + 3711', '14476*P^2 + 119795'],
    'transfer': ['m*L + 2*X', 'P^2 - (2*X - L)^2'],
}


def implies_pos(cons, expr):
    co, k = lin(expr)
    return not feasible(cons + [(tuple(-x for x in co), -k, '>=')])


def sing(e):
    """Singular text with every rational coefficient in front, in parentheses (Singular reads x^2/3 as x^(2/3))."""
    e = sp.expand(sp.sympify(e))
    if e == 0:
        return '0'
    out = []
    for term in sp.Add.make_args(e):
        c, mono = term.as_coeff_Mul()
        c = sp.Rational(c)
        factors = []
        for f in sp.Mul.make_args(mono):
            if f == 1:
                continue
            base, ex = f.as_base_exp()
            assert base.is_Symbol and ex.is_Integer and ex > 0, term
            factors.append(str(base) if ex == 1 else '%s^%d' % (base, ex))
        out.append('(%s/%s)' % (c.p, c.q) + ''.join('*' + f for f in factors))
    return ' + '.join(out)


def main():
    t0 = time.time()
    faces = json.loads((HERE / 'faces.json').read_text())
    report = []
    for mode, recs in faces.items():
        for rec in recs:
            cons = [parse(s) for s in rec['cell']]
            rules = {SYM[k]: sp.sympify(v, locals=SYM) for k, v in rec['hull'].items()}
            free = [s for s in (m, b, q) if s not in rules]
            nz = [g for g in ('dl', 'hF') if g not in __import__('os').environ.get('DROP', '').split(',')]
            why = []
            if mode in ('iiX', 'iiSpin', 'fast', 'C', 'D'):
                nz.append('L')
            if mode in ('fast', 'polar', 'C', 'D'):
                nz.append('X')
            if mode in ('iiSpin', 'C', 'D'):
                nz.append('P')
            if mode in ('regular', 'polar', 'fast') and implies_pos(cons, 'q'):
                nz.append('P'); why.append('q>0 on cell')
            if mode == 'iiX' and implies_pos(cons, 'm + 1'):
                nz.append('X'); why.append('m>-1 on cell')
            eqs = [sp.sympify(f, locals=SYM) for f in rec['faces'].values()]
            if mode.startswith('ii'):
                eqs.append(L ** 2 + 1)
            if mode in ('C', 'D'):
                eqs.append(sp.expand((m * L + 2 * X).xreplace(rules)))
            # strict constraint forms of the cell, restricted to the hull: positive on the cell
            for s in rec['cell']:
                co, k, rel = parse(s)
                if rel != '>':
                    continue
                f = sp.expand((co[0] * m + co[1] * b + co[2] * q + k).xreplace(rules))
                f = sp.nsimplify(f)
                if f.free_symbols:
                    nz.append(str(f))
            for s in free:
                if implies_pos(cons, str(s)):
                    nz.append(str(s))
                elif implies_pos(cons, '-' + str(s)):
                    nz.append('-' + str(s))
            consts = sorted({str(x) for e in eqs for x in e.free_symbols} & set(CONSTS) | {'dl', 'hF'})
            evars = [str(s) for s in free]
            ring_vars = ['X', 'L', 'P', 'w', 'y'] + consts + evars
            script = [singular.ring(0, ring_vars, order='dp')]
            script.append('ideal I0 = ' + ', '.join(sing(e) for e in eqs) + ';')
            script.append('poly NZ = ' + '*'.join('(' + sing(sp.sympify(z, locals=SYM)) + ')' for z in nz) + ';')
            script.append('ideal J = I0, w*NZ - 1;')
            elim = '*'.join(['X', 'L', 'P', 'w', 'y'] + consts)
            if rec['kind'] == 'exclude':
                script.append('ideal E = eliminate(J, %s);' % elim)
                script.append(singular.emit('E', 'E'))
            else:
                for i, tg in enumerate(TARGETS[rec['kind']]):
                    tg_h = sing(sp.sympify(tg.replace('^', '**'), locals=SYM).xreplace(rules))
                    assert sp.expand(sp.sympify(tg_h.replace('^', '**'), locals=SYM)
                                     - sp.sympify(tg.replace('^', '**'), locals=SYM).xreplace(rules)) == 0
                    script.append('ideal K%d = std(J + ideal(1 - y*(%s)));' % (i, tg_h))
                    script.append(singular.emit('T%d' % i, 'reduce(1, K%d)' % i))
            run = singular.run('\n'.join(script) + '\n', timeout=600, max_rss_gb=3)
            assert run.ok, run.summary()
            if rec['kind'] == 'exclude':
                gens = [g for g in run.values['E'].split(',') if g.strip()]
                fac = [str(sp.factor(sp.sympify(g.replace('^', '**'), locals=SYM))) for g in gens]
                unit = any(sp.sympify(g.replace('^', '**')).is_number and sp.sympify(g.replace('^', '**')) != 0
                           for g in gens)
                res = 'E=(1)' if unit else 'E=' + '; '.join(fac)
            else:
                vals = [run.values['T%d' % i].strip() for i in range(len(TARGETS[rec['kind']]))]
                res = 'targets in radical: ' + str([v == '0' for v in vals])
            line = '%-8s %-28s %-9s free=%s nz=%s | %s' % (mode, rec['label'], rec['kind'], evars, nz, res)
            print(line, flush=True)
            report.append({'mode': mode, 'label': rec['label'], 'kind': rec['kind'], 'free': evars,
                           'nonzero': nz, 'result': res})
    if not __import__('os').environ.get('DROP'): (HERE / 'decide.json').write_text(json.dumps(report, indent=1) + '\n')
    print('time %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
