"""Optional polynomial-unit charts for the X29 parametric model.

Every newly inverted polynomial is explicit and retained as f*iv_f=1.
Affine pivots are accepted only after exact quotient tests show their
coefficient is a constant times declared unit factors. No other division
is permitted. The original parametric exporter is unchanged.
"""
import argparse
import json
from pathlib import Path
import time
from fractions import Fraction
import sympy as sp
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx
from parametric_model import ParametricModel
from model import laurent_reduce, span_reduce


class PolynomialUnitModel(ParametricModel):
    def __init__(self, *args, unit_polynomials=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.unit_specs = list(unit_polynomials)
        old_names = list(self.names)
        self.names += [f'iv_poly{i}' for i in range(len(self.unit_specs))]
        self.ctx = (nmod_mpoly_ctx.get(self.names, self.prime, ordering='degrevlex') if self.prime
                    else fmpq_mpoly_ctx.get(self.names, ordering='degrevlex'))
        C = self.ctx
        padding = (0,) * len(self.unit_specs)
        def convert(f):
            return C.from_dict({m + padding: c for m, c in f.to_dict().items()})
        self.X = [convert(f) for f in self.X]
        self.eqs = [convert(f) for f in self.eqs]
        self.a = convert(self.a)
        # rankW is an explicitly protected chart coordinate, just like a
        # selected low parameter. Allow guards in it without pretending it
        # is a second-jet parameter or opening arbitrary kernel variables.
        self.polynomial_unit_coordinates = list(self.free_parameters)
        if self.rankchart:
            assert self.names.index('rankW') in self.protected
            self.polynomial_unit_coordinates.append('rankW')
        symbols = {name: sp.Symbol(name) for name in self.polynomial_unit_coordinates}
        self.extra_units = []
        for i, source in enumerate(self.unit_specs):
            expression = sp.sympify(source, locals=symbols)
            if not expression.free_symbols <= set(symbols.values()):
                raise ValueError('unit polynomial must involve only independent low coordinates or protected rankW')
            pol = sp.Poly(expression, *symbols.values())
            if any(not c.is_Rational for c in pol.coeffs()):
                raise ValueError('unit polynomial must have rational coefficients')
            f = C.constant(0)
            for powers, coeff in pol.terms():
                term = C.constant(self.scalar(str(coeff)))
                for name, power in zip(symbols, powers):
                    if power:
                        term *= C.gen(self.names.index(name)) ** power
                f += term
            if not f:
                raise ValueError('cannot localize the zero polynomial')
            self.extra_units.append((f, len(old_names) + i))
        self.protected += [iv for f, iv in self.extra_units]
        self.coefficient_indices = set(self.protected)
        self.unit_indices = {j for ab in self.pairs for j in ab} | {iv for f, iv in self.extra_units}
        self.inverse_variables = {}
        for a, b in self.pairs:
            self.inverse_variables[a] = C.gen(b)
            self.inverse_variables[b] = C.gen(a)
        for f, iv in self.extra_units:
            self.inverse_variables[iv] = f
        self.inverse_cache = {}
        self.linear_unit = None
        self.linear_cache = {}
        if len(self.extra_units) == 1:
            f, iv = self.extra_units[0]
            dd = f.to_dict()
            constant = dd.get((0,) * len(self.names), 0)
            linear = [(m.index(1), c) for m, c in dd.items() if sum(m) == 1]
            if len(dd) == 2 and len(linear) == 1 and linear[0][1] == 1 and constant:
                index = linear[0][0]
                for a, b in self.pairs:
                    if a == index:
                        self.linear_unit = (a, b, iv, self.scalar(constant),
                                            self.scalar(1 / Fraction(str(constant))))

    def linear_normal_form(self, a, b, c):
        key = (a, b, c)
        if key in self.linear_cache:
            return self.linear_cache[key]
        _, _, _, offset, inverse_offset = self.linear_unit
        if a and b:
            value = self.linear_normal_form(a - min(a, b), b - min(a, b), c)
            self.linear_cache[key] = value
            return value
        if a and c:
            branches = [(1, (a-1, b, c-1)), (-offset, (a-1, b, c))]
        elif b and c:
            branches = [(inverse_offset, (a, b, c-1)), (-inverse_offset, (a, b-1, c))]
        else:
            value = ((key, self.scalar(1)),)
            self.linear_cache[key] = value
            return value
        data = {}
        for factor, child in branches:
            for mon, coeff in self.linear_normal_form(*child):
                data[mon] = data.get(mon, 0) + factor * coeff
        if self.prime:
            data = {mon: coeff % self.prime for mon, coeff in data.items() if coeff % self.prime}
        value = tuple((mon, coeff) for mon, coeff in data.items() if coeff)
        self.linear_cache[key] = value
        return value

    def reduce_units(self, f):
        f = laurent_reduce(f, self.pairs, self.ctx)
        if not f or self.linear_unit is None:
            return f
        w, iw, ip, _, _ = self.linear_unit
        data = {}
        for mon, coeff in f.to_dict().items():
            for triple, factor in self.linear_normal_form(mon[w], mon[iw], mon[ip]):
                new = list(mon)
                new[w], new[iw], new[ip] = triple
                new = tuple(new)
                data[new] = data.get(new, 0) + coeff * factor
        if self.prime:
            data = {mon: coeff % self.prime for mon, coeff in data.items() if coeff % self.prime}
        return self.ctx.from_dict({mon: coeff for mon, coeff in data.items() if coeff})

    def invert_coefficient(self, cp):
        """Return exact inverse modulo declared relations, or None."""
        cp = self.reduce_units(cp)
        key = str(cp)
        if key in self.inverse_cache:
            return self.inverse_cache[key]
        if not cp:
            return None
        C = self.ctx
        data = cp.to_dict()
        common = [min(m[j] for m in data) if j in self.unit_indices else 0
                  for j in range(len(self.names))]
        rest = C.from_dict({tuple(m[j] - common[j] for j in range(len(m))): c
                           for m, c in data.items()})
        inverse = C.constant(1)
        for j, power in enumerate(common):
            if power:
                inverse *= self.inverse_variables[j] ** power
        for f, iv in self.extra_units:
            if f.is_constant():
                continue
            while rest:
                quotient, remainder = divmod(rest, f)
                if remainder:
                    break
                rest = quotient
                inverse *= C.gen(iv)
        if not rest or not rest.is_constant():
            self.inverse_cache[key] = None
            return None
        inverse = self.reduce_units(inverse / rest.coefficient(0))
        if self.linear_unit is not None:
            assert self.reduce_units(cp * inverse) == C.constant(1)
        self.inverse_cache[key] = inverse
        return inverse

    def polynomial_eliminate(self, lev):
        C = self.ctx
        count = 0
        while True:
            self.eqs = [e for e in self.eqs if e]
            best = None
            for ei, e in enumerate(self.eqs):
                dd = e.to_dict()
                candidates, bad = {}, set()
                for mon, coeff in dd.items():
                    support = [j for j, power in enumerate(mon)
                               if power and j not in self.coefficient_indices]
                    if len(support) == 1 and mon[support[0]] == 1:
                        j = support[0]
                        mm = list(mon); mm[j] = 0
                        candidates.setdefault(j, {})[tuple(mm)] = coeff
                    else:
                        bad.update(support)
                for j, data in candidates.items():
                    if j in bad or j in self.protected:
                        continue
                    cp = C.from_dict(data)
                    inverse = self.invert_coefficient(cp)
                    if inverse is None:
                        continue
                    key = (len(dd), -j)
                    if best is None or key < best[0]:
                        best = (key, ei, j, cp, inverse)
            if best is None:
                return count
            _, ei, j, cp, inverse = best
            e = self.eqs.pop(ei)
            rhs = self.reduce_units(-(e - cp * C.gen(j)) * inverse)
            self.pivot_records.append(dict(level=lev, variable=self.names[j], coefficient=str(cp),
                                            inverse=str(inverse), rhs_terms=len(rhs),
                                            explicit_polynomial_unit_chart=True))
            sub = list(C.gens()); sub[j] = rhs
            self.eqs = [self.reduce_units(f.compose(*sub)) if f.degrees()[j] else f for f in self.eqs]
            self.X = [self.reduce_units(f.compose(*sub)) if f.degrees()[j] else f for f in self.X]
            count += 1

    def eliminate(self, lev):
        self.eqs = [self.reduce_units(e) for e in self.eqs]
        self.X = [self.reduce_units(f) for f in self.X]
        count = self.polynomial_eliminate(lev)
        if self.span:
            while True:
                self.eqs = span_reduce(self.eqs, self.ctx, self.prime)
                n = self.polynomial_eliminate(lev)
                count += n
                if not n:
                    break
        return count

    def export(self, stem):
        super().export(stem)
        path = Path(stem + '.json')
        data = json.loads(path.read_text())
        relations = [f * self.ctx.gen(iv) - 1 for f, iv in self.extra_units]
        data.setdefault('equations', []).extend(str(e) for e in relations)
        for e in relations:
            for j, power in enumerate(e.degrees()):
                if power and self.names[j] not in data['variables']:
                    data['variables'].append(self.names[j])
        data['invariant_chart']['polynomial_units'] = [str(f) for f, iv in self.extra_units]
        data['invariant_chart']['polynomial_unit_allowed_coordinates'] = self.polynomial_unit_coordinates
        data['invariant_chart']['polynomial_inverse_relations'] = [str(e) + '=0' for e in relations]
        data['invariant_chart']['inverse_relations'] += [str(e) + '=0' for e in relations]
        data['invariant_chart']['polynomial_unit_scope'] = (
            'Only points where every displayed polynomial unit is nonzero. Its zero locus must be treated separately.')
        path.write_text(json.dumps(data, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=7)
    ap.add_argument('--pars', default='0,1,1,2,1')
    ap.add_argument('--free', default='s,w')
    ap.add_argument('--localize', default='s,w')
    ap.add_argument('--relations', default='h=2+w;omega=2-s')
    ap.add_argument('--unit-polynomial', action='append', default=[])
    ap.add_argument('--prime', type=int, default=0)
    ap.add_argument('--span', action='store_true')
    ap.add_argument('--tag', default='polyunit_a0sw')
    ap.add_argument('--stop-terms', type=int, default=1000000)
    ap.add_argument('--full-final', action='store_true', help='reconstruct final level for audit rather than compatibility only')
    args = ap.parse_args()
    relations = dict(item.split('=', 1) for item in args.relations.split(';') if item)
    M = PolynomialUnitModel(args.stage, args.pars.split(','), [v for v in args.free.split(',') if v], prime=args.prime,
                            localize=[s for s in args.localize.split(',') if s], relations=relations,
                            unit_polynomials=args.unit_polynomial)
    M.span = args.span
    for lev in (1, 2):
        assert not any(M.residual(lev))
    for lev in range(3, args.stage + 1):
        info = M.step(lev, compatibility_only=(lev == args.stage and lev >= 4 and not args.full_final))
        if lev == 3:
            M.use_rank_chart()
        M.export(f'swarm/X29/runs/{args.tag}_L{lev}')
        if info['terms'] + info['Xterms'] > args.stop_terms:
            print('Explicit term cap: not an emptiness conclusion.', flush=True)
            break


if __name__ == '__main__':
    main()
