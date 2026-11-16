"""M25: parametric version of the pointwise engine (pjet.Eng).

Some low jets are PARAMETERS (ring variables that are never solved for).  Pivots of the linear solves may then be
polynomials; they are accepted when they are, up to a constant, products of a fixed list of "unit" polynomials
phi_1, ..., phi_r (the guards of the branch).  Inverses are represented by formal ring variables z_j standing for
1/phi_j: a ring element is a sum of terms with denominators prod phi_j^(e_j), encoded by the exponents of the z_j.
No relation is ever applied inside the arithmetic; canon() brings an element to the form N * z^E with a z-free
numerator N not divisible by any phi_j with E_j > 0 (exact divisions only).  Results are valid on the open set
{phi_1 ... phi_r != 0}, and nothing else is ever divided by.
"""
import time
from pjet import *


class Eng2(Eng):
    def __init__(self, p, Lmax, numeric, params, core, units, extra_vars=(), verbose=False):
        """units: list of (zname, function (gens, eng) -> polynomial phi)"""
        znames = [z for z, f in units]
        Eng.__init__(self, p, Lmax, numeric, list(params) + list(core), extra_vars=list(extra_vars) + list(znames), verbose=verbose)
        self.params = list(params)
        self.core = list(core)
        self.units = []
        for z, fn in units:
            self.units.append((z, fn(self.gen, self)))
        self.zidx = [self.ix[z] for z, f in self.units]
        self.guard_log = []
        self.auto_guard = 0          # number of further units that may be declared automatically (needs spare z's)
        self.spare_z = []            # names of pre-allocated spare inverse variables
        self.auto_units = []         # (zname, polynomial) declared automatically: the guards of the branch

    # ---- canonical form N * z^E ----
    def canon(self, f):
        nz = len(self.zidx)
        if f.is_zero():
            return f, tuple([0] * nz)
        dg = f.degrees()
        if all(dg[i] == 0 for i in self.zidx):
            return f, tuple([0] * nz)
        groups = {}
        zi = self.zidx
        for m, c in f.to_dict().items():
            e = tuple(m[i] for i in zi)
            mm = list(m)
            for i in zi:
                mm[i] = 0
            groups.setdefault(e, {})[tuple(mm)] = c
        E = [max(e[j] for e in groups) for j in range(nz)]
        N = self.zero
        for e, dd in groups.items():
            t = self.ctx.from_dict(dd)
            for j in range(nz):
                if E[j] - e[j]:
                    t = t * self.units[j][1] ** (E[j] - e[j])
            N = N + t
        if N.is_zero():
            return N, tuple([0] * nz)
        for j in range(nz):
            phi = self.units[j][1]
            while E[j] > 0:
                q, r = divmod(N, phi)
                if r.is_zero():
                    N = q; E[j] -= 1
                else:
                    break
        return N, tuple(E)

    def topoly(self, N, E):
        if N.is_zero():
            return N
        for j, e in enumerate(E):
            if e:
                N = N * self.gen[self.units[j][0]] ** e
        return N

    def cnf(self, f):
        return self.topoly(*self.canon(f))

    def unit_inverse(self, cf):
        """inverse of cf if cf = const * (product of units) / (product of units), else None"""
        N, E = self.canon(cf)
        if N.is_zero():
            return None
        inv = self.one
        for j, e in enumerate(E):
            if e:
                inv = inv * self.units[j][1] ** e
        for j in range(len(self.units)):
            phi = self.units[j][1]
            while not N.is_constant():
                q, r = divmod(N, phi)
                if r.is_zero():
                    N = q
                    inv = inv * self.gen[self.units[j][0]]
                else:
                    break
        if not N.is_constant():
            return None
        return inv * pow(self.cval(N), -1, self.p)

    def numerator(self, f, strip=True):
        """z-free numerator of f; with strip: unit factors divided out"""
        N, E = self.canon(f)
        if strip and not N.is_zero():
            for j in range(len(self.units)):
                phi = self.units[j][1]
                while not N.is_constant():
                    q, r = divmod(N, phi)
                    if r.is_zero():
                        N = q
                    else:
                        break
        return N

    # ---- overrides ----
    def linear_solve(self, eqs, unknowns):
        eqs = [self.cnf(f) for f in eqs]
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
                if best is None and self.auto_guard > 0 and self.spare_z:
                    # declare the factors of the smallest available pivot as new units (guards) and retry this unknown
                    cand = None
                    for r, f in enumerate(eqs):
                        if f.is_zero() or f.degrees()[iu] != 1:
                            continue
                        cf = self.numerator(f.derivative(iu))
                        if cf.is_zero():
                            continue
                        if any(cf.degrees()[self.ix[v]] > 0 for v in remaining):
                            continue        # pivot must not involve unknowns still to be solved
                        if getattr(self, 'auto_guard_params_only', False) and \
                                any(d > 0 and self.names[i] not in self.params for i, d in enumerate(cf.degrees())):
                            continue        # only pivots that are polynomials in the parameters
                        if cand is None or len(cf) < len(cand):
                            cand = cf
                    if cand is not None:
                        newf = [q for q, e in cand.factor()[1]]
                        if len(newf) <= len(self.spare_z) and len(newf) <= self.auto_guard:
                            for q in newf:
                                z = self.spare_z.pop(0)
                                self.units.append((z, q)); self.zidx.append(self.ix[z])
                                self.auto_units.append((z, q)); self.auto_guard -= 1
                                if self.verbose:
                                    sq = str(q)
                                    print('   [guard] new unit for %s: %s' % (u, sq if len(sq) < 300 else '%d terms in %s' % (len(q), [n for n, dd in zip(self.names, q.degrees()) if dd])), flush=True)
                            progress = True
                            break
                if best is None:
                    for r, f in enumerate(eqs):
                        if f.is_zero() or f.degrees()[iu] != 1:
                            continue
                        cf = self.numerator(f.derivative(iu))
                        if cf.is_zero():
                            continue
                        fac = cf.factor()
                        msg = 'non-unit pivot for %s: %s' % (u, [(str(q) if len(q) < 12 else '%d terms in %s' % (len(q), [n for n, dd in zip(self.names, q.degrees()) if dd])) for q, e in fac[1]])
                        if msg not in self.guard_log:
                            self.guard_log.append(msg)
                            if self.verbose:
                                print('   [pivot] ' + msg, flush=True)
                        break
                    continue
                r, cf, inv = best
                f = eqs[r]
                expr = self.cnf((self.gen[u] * cf - f) * inv)
                imgs = list(self.ctx.gens()); imgs[iu] = expr
                neweqs = []
                for r2, f2 in enumerate(eqs):
                    if r2 == r or f2.is_zero():
                        continue
                    if f2.degrees()[iu] > 0:
                        f2 = self.cnf(f2.compose(*imgs))
                    if not f2.is_zero():
                        neweqs.append(f2)
                eqs = neweqs
                for n2 in list(solved):
                    if solved[n2].degrees()[iu] > 0:
                        solved[n2] = self.cnf(solved[n2].compose(*imgs))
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
                self.val[n] = self.cnf(v.compose(*imgs))
        newc = []
        for st, f in self.conditions:
            if not f.is_zero() and f.degrees()[ii] > 0:
                f = self.cnf(f.compose(*imgs))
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
                            expr = self.cnf((self.gen[n] * cf - f) * inv)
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

    def solve_core_auto(self, order, maxterms=10**9):
        """eliminate, in the given order, variables that occur linearly in some condition, declaring the factors of the
        (smallest) pivot as new units when necessary.  Returns the list of eliminated variables."""
        elim = []
        for n in order:
            if n not in self.pending and n not in self.core:
                continue
            iu = self.ix[n]
            cand = None
            for st, f in self.conditions:
                if f.is_zero() or f.degrees()[iu] != 1:
                    continue
                cf = f.derivative(iu)
                inv = self.unit_inverse(cf)
                if inv is not None:
                    cand = (f, cf, inv, None); break
                num = self.numerator(cf)
                if cand is None or (cand[3] is not None and len(num) < len(cand[3])):
                    cand = (f, cf, None, num)
            if cand is None:
                continue
            f, cf, inv, num = cand
            if inv is None:
                newf = [q for q, e in num.factor()[1]]
                if len(num) > maxterms or len(newf) > len(self.spare_z) or len(newf) > self.auto_guard:
                    continue
                for q in newf:
                    z = self.spare_z.pop(0)
                    self.units.append((z, q)); self.zidx.append(self.ix[z])
                    self.auto_units.append((z, q)); self.auto_guard -= 1
                    if self.verbose:
                        sq = str(q)
                        print('   [guard] new unit for %s: %s' % (n, sq if len(sq) < 300 else '%d terms in %s' % (len(q), [v for v, dd in zip(self.names, q.degrees()) if dd])), flush=True)
                inv = self.unit_inverse(cf)
                assert inv is not None
            expr = self.cnf((self.gen[n] * cf - f) * inv)
            if n in self.pending:
                self.pending.remove(n)
            if n in self.core:
                self.core.remove(n)
            self.subs_everywhere(n, expr)
            elim.append(n)
        return elim

    def clean_conditions(self):
        """z-free, unit-free numerators; proportional duplicates removed (the stored conditions are replaced)"""
        seen = set(); out = []
        for st, f in self.conditions:
            f = self.numerator(f)
            if f.is_zero():
                continue
            f = f * pow(int(f.leading_coefficient()), -1, self.p)
            key = str(f)
            if key not in seen:
                seen.add(key); out.append((st, f))
        self.conditions = out
        return out
