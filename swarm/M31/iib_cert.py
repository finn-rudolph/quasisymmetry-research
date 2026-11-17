"""M31: certificates (SLP files) for (AX)(ii-b) over Q:  s0 = 0, n2 = 0  =>  s1 = 0, nr3 = ni3 = 0.

Charts of the parameter plane {g0 != 0}:
   AB  g0 h0 (16 h0 + g0) != 0              raw: runs/iib_L9.json           (stage 9)
   C   h0 = 0                               raw: runs/iib_h0_L9.json        (stage 9)
   D   16 h0 + g0 = 0 (h0 != 0)             raw: runs/iib_A_L10.json        (stage 10)    [iib_certD.py]
usage: iib_cert.py AB|C
Writes runs/cert_iib_<chart>.slp; check with slp_verify.py (python-flint) and slp2singular.py (Singular)."""
import sys, os, subprocess, time, re
from slp import SLP, parse_poly

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, 'runs')
PARS = ('h0', 'g0', 's0')


def vkey(n):
    return (int(''.join(ch for ch in n if ch.isdigit())), n)


def dedupe(S, active):
    seen = set(); out = []
    for k in active:
        if k is None or S.el[k].is_zero():
            continue
        key = str(S.el[k])
        if key not in seen:
            seen.add(key); out.append(k)
    return out


def linear_elim(S, active, order, verbose=True, pars=PARS):
    """eliminate, in the given order of preference, variables occurring linearly in an active element with a coefficient
    in Q[parameters]; returns (active, pivots) with pivots = [(variable, element index)]"""
    pivots = []
    unknown = list(order)
    changed = True
    while changed:
        changed = False
        active = dedupe(S, active)
        for v in unknown:
            iv = S.ix[v]
            best = None
            for k in active:
                f = S.cof(k)
                if f.degrees()[iv] != 1:
                    continue
                cf = S.coef(f, v, 1)
                if any(dd > 0 and S.names[i] not in pars for i, dd in enumerate(cf.degrees())):
                    continue
                if best is None or len(f) < len(S.cof(best)):
                    best = k
            if best is None:
                continue
            new = []
            for k in active:
                if k == best:
                    continue
                if (S.shadow(k) - S.shadow(best)).is_zero() or (S.shadow(best) - S.one).is_zero():
                    new.append(S.psub(k, best, v))
                else:
                    new.append(k)
            if verbose:
                print('   eliminated %s: pivot element %d, coefficient %s' % (v, best, S.coef(S.cof(best), v, 1).factor()), flush=True)
            active = dedupe(S, new)
            pivots.append((v, best))
            unknown.remove(v)
            changed = True
            break
    return active, pivots


def singular(script, timeout=600):
    r = subprocess.run(['taskset', '-c', os.environ.get('M31_CORES', '0-5'), 'timeout', str(timeout), 'Singular', '-q'],
                       input=script, capture_output=True, text=True)
    return r.stdout


def sing_lift(polys, target, vars_, timeout=600):
    """multipliers u_j with sum u_j polys_j = target (strings), or None"""
    scr = 'ring r = 0, (%s), dp;\n' % ','.join(vars_)
    scr += 'ideal I = %s;\npoly tg = %s;\n' % (',\n'.join(polys), target)
    scr += 'ideal G = std(I);\nif (reduce(tg, G) != 0) { print("NOTIN"); quit; }\n'
    scr += 'matrix M = lift(I, tg);\nint i;\nfor (i = 1; i <= nrows(M); i++) { print("U:" + string(M[i, 1])); }\nprint("DONE");\nquit;\n'
    out = singular(scr, timeout)
    if 'NOTIN' in out or 'DONE' not in out:
        return None
    return [ln[2:] for ln in out.split('\n') if ln.startswith('U:')]


def sing_rabinowitsch(polys, guard, vars_, timeout=600):
    """multipliers m_j (polynomials, strings) and M with sum m_j polys_j = guard^M, from liftstd of (polys, 1 - tt guard)"""
    scr = 'ring r = 0, (tt,%s), dp;\n' % ','.join(vars_)
    scr += 'ideal I = %s,\n1 - tt*(%s);\n' % (',\n'.join(polys), guard)
    scr += 'matrix T;\nideal G = liftstd(I, T);\nint i; int k = 0;\nfor (i = 1; i <= ncols(G); i++) { if (deg(G[i]) == 0) { k = i; } }\n'
    scr += 'if (k == 0) { print("NOTUNIT"); quit; }\nnumber c = leadcoef(G[k]);\n'
    scr += 'for (i = 1; i <= nrows(T); i++) { print("U:" + string(T[i, k] / c)); }\nprint("DONE");\nquit;\n'
    out = singular(scr, timeout)
    if 'NOTUNIT' in out or 'DONE' not in out:
        return None
    return [ln[2:] for ln in out.split('\n') if ln.startswith('U:')]


def clear_t(S2, us, guard_poly, tname='tt'):
    """us: polynomials in a ring with the extra variable tt; returns (M, [G^M u_j(tt = 1/G)])"""
    it = S2.ix[tname]
    M = max([u.degrees()[it] for u in us if not u.is_zero()] or [0])
    Gp = [S2.one]
    for i in range(M):
        Gp.append(Gp[-1] * guard_poly)
    out = []
    for u in us:
        acc = S2.zero
        for mon, co in u.to_dict().items():
            e = mon[it]
            mon2 = list(mon); mon2[it] = 0
            acc = acc + S2.ctx.from_dict({tuple(mon2): co}) * Gp[M - e]
        out.append(acc)
    return M, out


def chart_AB():
    """chart g0 h0 (16 h0 + g0) != 0 (charts A and B of the notes together)"""
    guards = ['g0', 'h0', '16*h0+g0']
    S = SLP(os.path.join(RUNS, 'iib_L9.json'), guards)
    g = S.gen
    order = ['s1v', 's2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6']
    S.note('chart AB of (AX)(ii-b): g0 h0 (16 h0 + g0) != 0; linear elimination of %s' % ' '.join(order))
    active, pivots = linear_elim(S, list(range(S.nraw)), order)
    piv = dict(pivots)
    n = g['nr3']
    for k in active:
        S.set_shadow(k, n)             # every remaining condition is n * cofactor
    print('chart AB: %d conditions n * f_i left, cofactor terms %s' % (len(active), [len(S.cof(k)) for k in active]), flush=True)
    S.note('the remaining conditions are nr3 * f_i; elimination of nr3, a3v, a4v inside the cofactors f_i')
    act2, piv2 = linear_elim(S, active, ['nr3', 'a3v', 'a4v'])
    cof = [S.cof(k) for k in act2]
    for f in cof:
        assert all(dd == 0 or S.names[i] in ('h0', 'g0', 'a2v') for i, dd in enumerate(f.degrees()))
    print('   %d elements n * p_j(a2, h, g): terms %s, degrees in a2 %s' % (len(cof), [len(f) for f in cof], [S.deg(f, 'a2v') for f in cof]), flush=True)
    us = sing_lift([str(f) for f in cof], 'h0', ['a2v', 'h0', 'g0'])
    assert us is not None, 'h0 is not in the ideal (p_j)'
    print('   h0 = sum u_j p_j in Q[a2, h0, g0]; multiplier terms %s' % [len(parse_poly(u, S.ctx, S.ix)) for u in us], flush=True)
    S.note('Bezout identity h0 = sum u_j p_j in Q[a2v, h0, g0] (Singular lift), applied to the elements nr3 * p_j')
    kfin = S.step([(k, parse_poly(u, S.ctx, S.ix)) for k, u in zip(act2, us)], strip=False)
    S.claim(kfin, n * g['h0'])
    # ---- the other targets: s1 (raw), ni3 (its pivot with nr3 killed)
    k_s1 = piv['s1v']
    S.claim(k_s1, (g['h0'] * 16 + g['g0']) * g['s1v'])
    zero = back_substitute(S, pivots, {'nr3': kfin, 's1v': k_s1}, ['s1v', 'nr3', 'ni3', 's2v'])
    assert 'ni3' in zero
    S.claim(zero['ni3'], S.el[zero['ni3']])
    return S


def back_substitute(S, pivots, zero, unknown, verbose=True):
    """pivots in elimination order; zero: variable -> element index of (unit * variable).  Going backwards, kill the
    variables already known to vanish in each pivot; a pivot reduced to (parameters) * variable is a new zero."""
    for v, k in reversed(pivots):
        if v in zero:
            continue
        for u in unknown:
            if u != v and u in zero and S.deg(S.el[k], u) > 0:
                k = S.kill(k, u, zero[u])
        f = S.el[k]
        if S.deg(f, v) == 1 and all(dd == 0 or S.names[i] in PARS or S.names[i] == v for i, dd in enumerate(f.degrees())) \
                and S.coef(f, v, 0).is_zero():
            zero[v] = k
            if verbose:
                print('   %s = 0: element %d = %s' % (v, k, f.factor()), flush=True)
    return zero


def chart_C():
    S = SLP(os.path.join(RUNS, 'iib_h0_L9.json'), ['g0'])
    g = S.gen
    S.note('chart C of (AX)(ii-b): h0 = 0')
    order = ['s1v', 'nr3', 'ni3', 's2v']
    active, pivots = linear_elim(S, list(range(S.nraw)), order)
    zero = back_substitute(S, pivots, {}, order)
    for v in ('s1v', 'nr3', 'ni3'):
        assert v in zero, v
        S.claim(zero[v], S.el[zero[v]])
    return S


if __name__ == '__main__':
    which = sys.argv[1]
    t0 = time.time()
    S = chart_C() if which == 'C' else chart_AB()
    path = os.path.join(RUNS, 'cert_iib_%s.slp' % which)
    size = S.write(path)
    print('written %s: %d elements, %.2f MB (%.1fs)' % (os.path.relpath(path, os.path.join(HERE, '..', '..')), len(S.el), size / 1e6, time.time() - t0))
