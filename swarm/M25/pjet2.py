"""M25: parametric version of the pointwise engine (pjet.Eng).

Some low jets are PARAMETERS (ring variables that are never solved for).  Pivots of the linear solves may then be
polynomials in the parameters; they are accepted when they are, up to a constant, products of a fixed list of
"unit" polynomials f_1, ..., f_r (the guards of the branch).  Inverses are represented by extra ring variables
z_j = 1/f_j; elements are polynomials in (jets, z) taken modulo the relations z_j f_j - 1, normal form by division
(the relations form a Groebner basis: leading monomials z_j * lm(f_j) are pairwise coprime).
All results are therefore valid on the open set {f_1 ... f_r != 0}, and nothing is divided by anything else.
"""
import time
from pjet import *


class Eng2(Eng):
    def __init__(self, p, Lmax, numeric, params, core, units, extra_vars=(), verbose=False):
        """units: list of (zname, function gens -> polynomial f)  (f must only involve parameters)"""
        znames = [z for z, f in units]
        Eng.__init__(self, p, Lmax, numeric, list(params) + list(core), extra_vars=list(znames) + list(extra_vars), verbose=verbose)
        self.params = list(params)
        self.core = list(core)
        self.units = []
        for z, fn in units:
            f = fn(self.gen, self)
            self.units.append((z, f, self.gen[z] * f - 1))
        self.zidx = [self.ix[z] for z, f, r in self.units]
        self.guard_log = []

    # ---- normal form modulo z_j f_j = 1 ----
    def nf(self, f):
        if f.is_zero():
            return f
        dg = f.degrees()
        if all(dg[i] == 0 for i in self.zidx):
            return f
        changed = True
        while changed:
            changed = False
            for (z, fj, rel), iz in zip(self.units, self.zidx):
                if f.is_zero():
                    return f
                if f.degrees()[iz] == 0:
                    continue
                q, r = divmod(f, rel)
                if not q.is_zero():
                    f = r
                    changed = True
        return f

    def unit_inverse(self, cf):
        """inverse of cf modulo the relations if cf is a constant times a product of units and z's, else None"""
        cf = self.nf(cf)
        if cf.is_zero():
            return None
        inv = self.one
        # strip z-content
        tc = cf.term_content()
        mon = list(tc.monoms()[0])
        for (z, fj, rel), iz in zip(self.units, self.zidx):
            e = mon[iz]
            if e:
                cf = cf / self.gen[z] ** e
                inv = inv * fj ** e
        # trial division by the unit polynomials
        for (z, fj, rel), iz in zip(self.units, self.zidx):
            while True:
                if cf.is_constant():
                    break
                q, r = divmod(cf, fj)
                if r.is_zero():
                    cf = q
                    inv = inv * self.gen[z]
                else:
                    break
        if not cf.is_constant():
            return None
        c = self.cval(cf)
        return self.nf(inv * pow(c, -1, self.p))

    def clear_z(self, f):
        """z-free numerator of f (multiply by powers of the units), then divide out unit factors and content"""
        f = self.nf(f)
        if f.is_zero():
            return f
        for (z, fj, rel), iz in zip(self.units, self.zidx):
            e = f.degrees()[iz]
            if e:
                f = self.nf(f * fj ** e)
                assert f.degrees()[iz] == 0, 'z not cleared'
        for (z, fj, rel), iz in zip(self.units, self.zidx):
            while not f.is_zero() and not f.is_constant():
                q, r = divmod(f, fj)
                if r.is_zero():
                    f = q
                else:
                    break
        return f

    # ---- overrides ----
    def linear_solve(self, eqs, unknowns):
        p = self.p
        eqs = [self.nf(f) for f in eqs]
        eqs = [f for f in eqs if not f.is_zero()]
        solved = {}
        remaining = list(unknowns)
        progress = True
        while progress and remaining:
            progress = False
            for u in list(remaining):
                if progress:
                    break
                iu = self.ix[u]
                best = None
                for r, f in enumerate(eqs):
                    if f.is_zero() or f.degrees()[iu] != 1:
                        continue
                    cf = f.derivative(iu)
                    inv = self.unit_inverse(cf)
                    if inv is None:
                        continue
                    if best is None or len(f) < len(eqs[best[0]]):
                        best = (r, cf, inv)
                if best is None:
                    # diagnostic: a pivot that depends on parameters only but is not a product of the declared units
                    for r, f in enumerate(eqs):
                        if f.is_zero() or f.degrees()[iu] != 1:
                            continue
                        cf = self.clear_z(f.derivative(iu))
                        dg = cf.degrees()
                        if all(dg[self.ix[n]] == 0 for n in self.names if n not in self.params):
                            fac = cf.factor()
                            msg = 'non-unit parameter pivot for %s: %s' % (u, [str(q) for q, e in fac[1]])
                            if msg not in self.guard_log:
                                self.guard_log.append(msg)
                                if self.verbose:
                                    print('   [pivot] ' + msg, flush=True)
                            break
                    continue
                r, cf, inv = best
                f = eqs[r]
                expr = self.nf((self.gen[u] * cf - f) * inv)
                imgs = list(self.ctx.gens()); imgs[iu] = expr
                neweqs = []
                for r2, f2 in enumerate(eqs):
                    if r2 == r or f2.is_zero():
                        continue
                    if f2.degrees()[iu] > 0:
                        f2 = self.nf(f2.compose(*imgs))
                    if not f2.is_zero():
                        neweqs.append(f2)
                eqs = neweqs
                for n2 in list(solved):
                    if solved[n2].degrees()[iu] > 0:
                        solved[n2] = self.nf(solved[n2].compose(*imgs))
                solved[u] = expr
                remaining.remove(u)
                progress = True
        return solved, eqs, remaining

    def subs_everywhere(self, name, expr):
        imgs = list(self.ctx.gens())
        imgs[self.ix[name]] = expr
        ii = self.ix[name]
        for n, v in list(self.val.items()):
            if not v.is_zero() and v.degrees()[ii] > 0:
                self.val[n] = self.nf(v.compose(*imgs))
        newc = []
        for st, f in self.conditions:
            if not f.is_zero() and f.degrees()[ii] > 0:
                f = self.nf(f.compose(*imgs))
            if not f.is_zero():
                newc.append((st, f))
        self.conditions = newc
        self.val[name] = expr

    def solve_core_linear(self, allowed=None):
        changed = True
        elim = []
        while changed:
            changed = False
            for st, f in self.conditions:
                if f.is_zero():
                    continue
                dg = f.degrees()
                for n in list(self.pending) + list(self.core):
                    if allowed is not None and n not in allowed:
                        continue
                    iu = self.ix[n]
                    if dg[iu] == 1:
                        cf = f.derivative(iu)
                        inv = self.unit_inverse(cf)
                        if inv is not None:
                            expr = self.nf((self.gen[n] * cf - f) * inv)
                            if n in self.pending:
                                self.pending.remove(n)
                            if n in self.core:
                                self.core.remove(n)
                            self.subs_everywhere(n, expr)
                            elim.append(n)
                            changed = True
                            break
                if changed:
                    break
        return elim

    def clean_conditions(self):
        """z-free, unit-free numerators; proportional duplicates removed"""
        seen = set(); out = []
        for st, f in self.conditions:
            f = self.clear_z(f)
            if f.is_zero():
                continue
            f = f * pow(int(f.leading_coefficient()), -1, self.p)
            key = str(f)
            if key not in seen:
                seen.add(key); out.append((st, f))
        self.conditions = out
        return out
