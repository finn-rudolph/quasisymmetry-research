"""M41: eliminant of (AX)-type statements on a line through parameter space, mod p (exceptional values on the line
over the algebraic closure of F_p).

usage (repository root):
  python swarm/M41/line_elim.py --part iib --p 107 --L 9 --line g0=-16*t,h0=t [--target s1v] [--timeout 900]
         [--work DIR] [--json OUT] [--pre 1] [--threads N]
--line: each parameter as an affine function of the line parameter t (integers mod p): 'h0=t,g0=-16*t' or
'h0=0,g0=t' or 'h0=3,g0=5,s0=t'.  The conditions (M31 export, stage <= L) are restricted to the line, eliminated
linearly with numeric pivots (t protected), then msolve -g 2 -e k with t last and the Rabinowitsch target (or none:
the ideal itself for part i), and the elimination ideal in t is factored over F_p (python-flint).
Output: degree of the eliminant, factor degrees with multiplicities, F_p-roots.  Evidence: mod p (CLAIM).
The hypotheses g0 != 0 (and s0 != 0 for part i) are saturated as guards (variables zg*) where they depend on t.
"""
import sys, os, time, json, argparse, re
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
from flint import nmod_mpoly_ctx, nmod_poly, Ordering
from qslib.engines.axis import lin_elim
from qslib import msolve as qm
from census import PARTS, load_export, ROOT


def parse_line(spec, params, p):
    """'h0=t,g0=-16*t+3' -> {param: (a, b)} meaning param = a*t + b."""
    out = {}
    for item in spec.split(','):
        k, v = item.split('=')
        v = v.replace(' ', '').replace('-', '+-')
        a = b = 0
        for term in v.split('+'):
            if not term:
                continue
            if 't' in term:
                c = term.replace('*t', '').replace('t', '')
                a += int(c) if c not in ('', '+', '-') else (-1 if c == '-' else 1)
            else:
                b += int(term)
        out[k] = (a % p, b % p)
    missing = [q for q in params if q not in out]
    if missing:
        raise SystemExit('line: missing parameters %s' % missing)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--part', required=True, choices=sorted(PARTS))
    ap.add_argument('--p', type=int, required=True)
    ap.add_argument('--L', type=int, default=10)
    ap.add_argument('--line', required=True)
    ap.add_argument('--target', default=None, help="default: the first target of the part; 'none' for part i")
    ap.add_argument('--export', default=None)
    ap.add_argument('--timeout', type=float, default=900)
    ap.add_argument('--threads', type=int, default=1)
    ap.add_argument('--work', default=None)
    ap.add_argument('--json', default=None)
    ap.add_argument('--append', default=None, help='JSON file (a line_elim record with coeffs, or {"coeffs": [...]}) '
                    'whose polynomial in t is appended as an equation (e.g. a lower-stage eliminant)')
    ap.add_argument('--unit', type=int, default=0, help='1: no elimination, only the unit test (msolve -g 1)')
    ap.add_argument('--rur', type=int, default=0, help='1: msolve -P 1 (zero-dimensional input; t last must separate)')
    ap.add_argument('--pre', type=int, default=0, help='1: start from a symbolic pre-elimination (census.py) on the '
                    'locus where the parameters constant on the line are fixed, the others symbolic (its guards on '
                    'the line are saturated too: the eliminant then holds off their roots)')
    a = ap.parse_args(argv)
    p = a.p
    exp, params, tdef = PARTS[a.part]
    target = (tdef[0] if tdef else None) if a.target is None else (None if a.target == 'none' else a.target)
    t0 = time.time()
    ctx, names, conds = load_export(a.export or os.path.join(ROOT, exp), p, a.L)
    line = parse_line(a.line, params, p)
    # new ring: the unknowns (names without the parameters) and t last
    unk = [n for n in names if n not in params]
    names2 = unk + ['t']
    ctx2 = nmod_mpoly_ctx.get(names2, p, Ordering.degrevlex)
    g2 = dict(zip(names2, ctx2.gens()))
    img = []
    for n in names:
        if n in params:
            aa, bb = line[n]
            img.append(g2['t'] * aa + bb)
        else:
            img.append(g2[n])
    pre_guards = []
    if a.pre:                                          # start from the symbolic pre-elimination of census.py
        from census import Census
        fixed = {q: bb for q, (aa, bb) in line.items() if aa == 0}     # parameters constant on the line
        sub = [','.join('%s=%d' % kv for kv in fixed.items())] if fixed else None
        C = Census(a.part, p, a.L, export=a.export, pre=True, work=a.work, timeout=a.timeout, subs=sub)
        base, gpolys = (C.subcores[0][1], C.subcores[0][2]) if fixed else (C.core, C.guards)
        for g in gpolys:
            gl = g.compose(*img, ctx=ctx2)
            if gl.is_zero():
                raise SystemExit('the line lies in the guard locus %s of the pre-elimination: use --pre 0' % g)
            if not gl.is_constant():
                pre_guards.append(gl)
    else:
        base = [f for st, f in conds]
    polys = [f.compose(*img, ctx=ctx2) for f in base]
    polys = [f for f in polys if not f.is_zero()]
    red, subs, _ = lin_elim(polys, names2, p, protect=(('t',) + ((target,) if target else ())))
    appended = None
    if a.append:
        with open(a.append) as fh:
            recs = [json.loads(x) for x in fh if x.strip()]
        rr = [r for r in recs if r.get('coeffs') and r.get('p', p) == p][-1]
        tt = ctx2.gens()[names2.index('t')]
        appended = sum((tt ** k * (c % p) for k, c in enumerate(rr['coeffs']) if c % p), ctx2.from_dict({}))
        red = red + [appended]
        print('appended the polynomial of degree %d in t from %s' % (appended.degrees()[names2.index('t')], a.append),
              flush=True)
    used = [n for n in names2 if any(f.degrees()[names2.index(n)] for f in red)]
    if 't' not in used:
        used.append('t')
    print('line %s, %s, p=%d, L=%d: %d conditions -> %d after elimination, %d variables %s (%.1fs)' % (
        a.line, a.part, p, a.L, len(polys), len(red), len(used), used, time.time() - t0), flush=True)
    work = a.work or os.environ.get('TMPDIR', '/tmp')
    os.makedirs(work, exist_ok=True)
    tag = re.sub(r'[^A-Za-z0-9]+', '_', a.line)
    path = os.path.join(work, 'line_%s_%d_L%d_%s_%s.ms' % (a.part, p, a.L, tag, target or 'base'))
    variables = [n for n in used if n != 't'] + ['t']
    tg = ctx2.gens()[names2.index(target)] if target else None
    # the hypotheses g0 != 0 (and s0 != 0 for part i) as guards where they are not constant on the line
    guards = []
    for q in ('g0', 's0'):
        if q in line and q in params and line[q][0] != 0 and (q == 'g0' or a.part == 'i'):
            guards.append(g2['t'] * line[q][0] + line[q][1])
    for g in pre_guards:                               # skip guards already present (up to a constant factor)
        if all((g * int(h.leading_coefficient()) - h * int(g.leading_coefficient())) != 0 for h in guards):
            guards.append(g)
    w = qm.write_input(path, red, p, variables, target=tg, guards=guards)
    nelim = 0 if (a.unit or a.rur) else len(w.variables) - 1
    if a.rur:                                      # msolve -P 1: DRL basis + FGLM; the eliminating polynomial of a
        r = qm.run_msolve(path, timeout=a.timeout, mode='solve', param=1, threads=a.threads)    # separating form
    else:
        r = qm.run_msolve(path, timeout=a.timeout, mode='g1' if a.unit else 'g2', threads=a.threads, elim=nelim)
    ans = r.answer
    rec = dict(part=a.part, p=p, L=a.L, line=a.line, target=target, guards=[str(g) for g in guards],
               appended=a.append, unit_mode=bool(a.unit),
               nvars=len(w.variables), npolys=len(red),
               seconds=round(r.seconds, 1), rss_mb=(r.max_rss_kb or 0) // 1024)
    if a.rur and ans.ok and ans.status == qm.SOLUTIONS and ans.dimension != 0:
        rec['status'] = 'RUR: positive-dimensional (msolve dimension %s)' % ans.dimension
        ans = None
    elif a.rur and ans.ok and ans.status == qm.SOLUTIONS:
        import ast
        txt = open(r.output_path).read().strip()
        txt = txt[:-1] if txt.endswith(':') else txt
        P = ast.literal_eval(txt.replace('\n', ''))
        lf, vs = P[1][4], P[1][3]
        rec['rur_degree'] = P[1][2]
        if list(lf) != [0] * (len(lf) - 1) + [1] or vs[-1] != 't':
            rec['status'] = 'RUR: t does not separate the solutions (linear form %s over %s)' % (lf, vs)
            ans = None
        else:
            coeffs = P[1][5][1][0][1]
            from flint import nmod_poly as _np
            E = _np([int(c) % p for c in coeffs], p)
            rec['status'] = 'eliminant (RUR, t separating)'
            rec['degree'] = E.degree()
            rec['coeffs'] = [int(c) for c in E.coeffs()]
            fac = E.factor()[1]
            rec['factor_degrees'] = sorted([(q.degree(), e) for q, e in fac])
            rec['roots'] = sorted(int(-q[0] * pow(int(q[1]), -1, p) % p) for q, e in fac if q.degree() == 1)
            ans = None
    if ans is None:
        pass
    elif not ans.ok:
        rec['status'] = 'NOANS: ' + ans.reason[:100]
    elif ans.is_unit:
        rec['status'] = 'unit'
    elif a.unit:
        rec['status'] = 'NOT unit'
        try:
            rec['vdim'] = ans.vdim()
        except Exception as e:                          # noqa: BLE001
            rec['vdim'] = 'err %s' % str(e)[:40]
    else:
        el = ans.elimination_ideal()
        rec['status'] = 'eliminant'
        rec['n_elim'] = len(el)
        polys_t = []
        for s in el:
            d = qm.parse_polynomial(s, ['t'])
            coeffs = [0] * (max(k[0] for k in d) + 1)
            for k, c in d.items():
                coeffs[k[0]] = int(c) % p
            polys_t.append(nmod_poly(coeffs, p))
        E = polys_t[0]
        for q in polys_t[1:]:
            E = E.gcd(q)
        rec['degree'] = E.degree()
        rec['coeffs'] = [int(c) for c in E.coeffs()]
        fac = E.factor()[1]
        rec['factor_degrees'] = sorted([(q.degree(), e) for q, e in fac])
        rec['roots'] = sorted(int(-q[0] * pow(int(q[1]), -1, p) % p) for q, e in fac if q.degree() == 1)
        rec['t_power'] = next((e for q, e in fac if q.degree() == 1 and int(q[0]) == 0), 0)
    print(json.dumps(rec), flush=True)
    if a.json:
        with open(a.json, 'a') as fh:
            fh.write(json.dumps(rec) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
