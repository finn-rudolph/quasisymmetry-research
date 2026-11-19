"""M42: symbolic stage-L raw conditions of (AX)(i) (M31 qexp, (h0,g0,s0) symbolic) and the stage-pure fraction-free
elimination of core_sym.py as a function, with a set of variables that are KEPT (not eliminated).
eliminate(L=9, keep=()) -> (polys (flint fmpq_mpoly), names, guards, elim list, ctx)"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M31'))
import qexp
from flint import fmpq, fmpz

PARS = ('h0', 'g0', 's0')
P0 = (Fraction(1), Fraction(-2), Fraction(3, 2))


def prim(f):
    if f.is_zero():
        return f
    den = fmpz(1); num = fmpz(0)
    cs = f.coeffs()
    for co in cs:
        den = den.lcm(co.q)
    for co in cs:
        num = num.gcd(co.p * (den // co.q))
    f = f * fmpq(den, num)
    return -f if f.leading_coefficient() < 0 else f


def raw(L=9, h0='sym', g0='sym', s0='sym'):
    E = qexp.QEng(L, h0, g0, s0, verbose=False)
    for w in range(5, L + 1):
        E.solve_stage(w)
    return E


def eliminate(L=9, keep=(), p0=P0, verbose=False, E=None):
    E = E or raw(L)
    ctx, names, gen, ix = E.ctx, E.names, E.gen, E.ix
    pidx = [ix[n] for n in PARS]

    def at_p0(c):
        val = Fraction(0)
        for mon, co in c.to_dict().items():
            t = Fraction(int(co.p), int(co.q))
            for i in range(3):
                t *= p0[i] ** int(mon[pidx[i]])
            val += t
        return val

    def par_only(c):
        return all(names[i] in PARS for i, dg in enumerate(c.degrees()) if dg)

    guards = [gen['g0']]
    polys = [(st, prim(f)) for st, lab, f in E.conditions]
    vkey = lambda n: (-int(''.join(ch for ch in n if ch.isdigit()) or 0), n)
    cand = sorted([n for n in names if n[0] in 'asn' and n != 's0' and n not in keep], key=vkey)
    zero = ctx.from_dict({})

    def dedupe(polys):
        seen = {}
        for st, f in polys:
            if f.is_zero():
                continue
            k = str(f)
            if k not in seen or st < seen[k][0]:
                seen[k] = (st, f)
        return list(seen.values())

    def strip_guards(f):
        for q in guards:
            while not f.is_zero():
                quo, rem = divmod(f, q)
                if not rem.is_zero():
                    break
                f = quo
        return f

    elim = []
    for w in range(9, L + 1):
        changed = True
        while changed:
            changed = False
            polys = dedupe(polys)
            for v in cand:
                iv = ix[v]
                best = None
                for st, f in polys:
                    if st > w or f.degrees()[iv] != 1:
                        continue
                    cf = f.derivative(iv)
                    if not par_only(cf) or at_p0(cf) == 0:
                        continue
                    key = (0 if cf.is_constant() else 1, st, len(cf), len(f))
                    if best is None or key < best[0]:
                        best = (key, st, f, cf)
                if best is None:
                    continue
                _, st0, f, cf = best
                if not cf.is_constant():
                    for q, _e in cf.factor()[1]:
                        q = prim(q)
                        if all(str(q) != str(g_) for g_ in guards):
                            guards.append(q)
                mg = -(f - cf * gen[v])
                img0 = list(ctx.gens()); img0[iv] = zero
                new = []
                for st, f2 in polys:
                    if f2 is f:
                        continue
                    d = f2.degrees()[iv]
                    if d == 0:
                        new.append((st, f2))
                        continue
                    acc, cur, fact = zero, f2, 1
                    for k in range(d + 1):
                        hk = cur.compose(*img0) * fmpq(1, fact)
                        if not hk.is_zero():
                            acc = acc + hk * mg ** k * cf ** (d - k)
                        cur = cur.derivative(iv)
                        fact *= (k + 1)
                    acc = prim(strip_guards(acc))
                    if not acc.is_zero():
                        new.append((max(st, st0), acc))
                polys = new
                elim.append((v, st0, str(cf)))
                cand.remove(v)
                if verbose:
                    print('  eliminated', v, 'stage', st0, 'pivot', cf, len(polys), 'polys', flush=True)
                changed = True
                break
        polys = dedupe(polys)
    return [f for st, f in polys], names, guards, elim, ctx


def used(polys, names):
    return [n for i, n in enumerate(names) if any(f.degrees()[i] for f in polys)]
