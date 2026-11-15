"""Selected-second-parameter invariant vacuum exporter for X29.

Writes only swarm/X29. Run through swarm/sw run X29. The free parameters
are protected from elimination, so exported equations retain their actual
projection coordinates. Every inverted coefficient is logged. Symbolic a
uses the explicit a != 0 chart; k != 0 is forced by W != 0.
"""
import argparse
import json
import re
import sys
import time
from fractions import Fraction
from pathlib import Path
import numpy as np
import sympy as sp
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx

sys.path.insert(0, 'swarm/X29')
from inv_model import InvariantModel
from inv_all_a import AllAModel
from model import laurent_reduce, span_reduce


def tracked_eliminate(eqs, X, ctx, protected, pairs, records, lev):
    """X13 constant/explicit-unit pivot algorithm, recording each division."""
    count = 0
    units = {j for ab in pairs for j in ab}
    while True:
        eqs = [e for e in eqs if e]
        best = None
        for ei, e in enumerate(eqs):
            d = e.to_dict()
            candidates = {}
            bad = set()
            for m, c in d.items():
                if not c:
                    continue
                support = [j for j, v in enumerate(m) if v and j not in units]
                if len(support) == 1 and m[support[0]] == 1:
                    j = support[0]
                    mm = list(m)
                    mm[j] = 0
                    candidates.setdefault(j, []).append((tuple(mm), c))
                else:
                    bad.update(support)
            for j, terms in candidates.items():
                if j in bad or j in protected or len(terms) != 1:
                    continue
                key = (len(d), -j)
                if best is None or key < best[0]:
                    best = (key, ei, j, terms[0])
        if best is None:
            break
        _, ei, j, (m, coef) = best
        e = eqs.pop(ei)
        mm = list(m)
        for a, b in pairs:
            mm[a], mm[b] = mm[b], mm[a]
        cp = ctx.from_dict({m: coef})
        ip = ctx.from_dict({tuple(mm): 1}) / coef
        rhs = laurent_reduce(-(e - cp * ctx.gen(j)) * ip, pairs, ctx)
        records.append(dict(level=lev, variable=str(ctx.gen(j)), coefficient=str(cp),
                            inverse=str(ip), rhs_terms=len(rhs)))
        subst = list(ctx.gens())
        subst[j] = rhs
        eqs = [laurent_reduce(f.compose(*subst), pairs, ctx)
               if f.degrees()[j] > 0 else f for f in eqs]
        X = [laurent_reduce(f.compose(*subst), pairs, ctx)
             if f.degrees()[j] > 0 else f for f in X]
        count += 1
    return eqs, X, count


class ParametricModel(AllAModel):
    def __init__(self, L, pars, free, prime=0, localize=(), rank=True, relations=None):
        assert len(pars) == 5
        relations = dict(relations or {})
        if len(free) != len(set(free)):
            raise ValueError('duplicate free coordinate')
        if any(not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', name) for name in free):
            raise ValueError('free coordinate names must be ASCII identifiers')
        physical_labels = {'a', 'h', 'k', 'r', 't', 's', 'omega'}
        auxiliary = [name for name in free if name not in physical_labels]
        if any(name in {'ia', 'rankW'} or name.startswith('iv_') or
               re.fullmatch(r'k[0-9]+v[0-9]+', name) for name in auxiliary):
            raise ValueError('auxiliary coordinate collides with an internal name')
        strain_coordinates = bool((set(free) | set(relations)) & {'s', 'omega'})
        labels = ['a', 'h', 'k', 's', 'omega'] if strain_coordinates else ['a', 'h', 'k', 'r', 't']
        parameter_values = list(pars)
        if strain_coordinates:
            rr, tt = map(Fraction, pars[3:])
            parameter_values[3:] = [str((rr + tt) / 2), str((rr - tt) / 2)]
        if not (set(free) & physical_labels) <= set(labels):
            raise ValueError('do not mix raw r,t and strain s,omega coordinates')
        if not set(localize) <= set(labels) | set(auxiliary):
            raise ValueError('localization names must use physical or auxiliary low coordinates')
        if not set(relations) <= set(labels) - {'a'} - set(free):
            raise ValueError('relations may replace fixed low coordinates except a; not free coordinates')
        if set(relations) & set(localize):
            raise ValueError('a mapped coordinate cannot be localized directly; use an independent parameter')
        symbols = {name: sp.Symbol(name) for name in free}
        coordinate_expressions = {
            name: symbols[name] if name in free else sp.Rational(value)
            for name, value in zip(labels, parameter_values)}
        parsed_relations = {}
        for name, expression in relations.items():
            expression = sp.sympify(expression, locals=symbols)
            if not expression.free_symbols <= set(symbols.values()):
                raise ValueError('affine relation may depend only on the selected free parameters')
            pol = sp.Poly(expression, *symbols.values())
            if pol.total_degree() > 1 or any(not c.is_Rational for c in pol.coeffs()):
                raise ValueError('low-coordinate relations must be affine with rational coefficients')
            parsed_relations[name] = pol
            coordinate_expressions[name] = expression
        # Reuse the exact bilinear assembly/parity arrays, then construct a
        # context containing only the requested low parameters.
        InvariantModel.__init__(self, L, pars, free2=False, prime=prime)
        self.free_parameters = [name for name in labels if name in free] + auxiliary
        self.auxiliary_parameters = auxiliary
        self.fixed_parameters = {name: value for name, value in zip(labels, parameter_values)
                                 if name not in free and name not in relations}
        self.coordinate_relations = {name: str(pol.as_expr()) for name, pol in parsed_relations.items()}
        ca, ch, ck, cr, ct = (coordinate_expressions[name] for name in labels)
        if strain_coordinates:
            cr, ct = cr + ct, cr - ct
        self.physical_low_map = {name: str(sp.expand(expression))
                                 for name, expression in zip(['a', 'h', 'k', 'r', 't'], [ca, ch, ck, cr, ct])}
        self.freea = 'a' in free
        self.free2 = bool(set(free) - {'a'})
        self.unit_k = False
        self.strain_coords = strain_coordinates
        self.localize_generic = False
        self.zero_h = False
        self.rankchart = rank
        self.sym_a = sp.Symbol('a')
        self.symbol_denominators = {}
        self.pivot_records = []
        self.names = list(self.free_parameters)
        self.pairs = []
        # W != 0 implies k != 0. Symbolic a currently needs a != 0;
        # this is explicitly recorded and does NOT cover a=0.
        forced = (['a'] if self.freea else []) + (['k'] if rank and 'k' in free else [])
        for name in dict.fromkeys(list(localize) + forced):
            if name not in free:
                if not Fraction(self.fixed_parameters[name]):
                    raise ValueError('cannot localize fixed zero parameter ' + name)
                continue
            j = self.names.index(name)
            iv = 'ia' if name == 'a' else 'iv_' + name
            k = len(self.names)
            self.names.append(iv)
            self.pairs.append((j, k))
        self.kvars = {}
        for lev in range(3, L + 1):
            self.kvars[lev] = list(range(len(self.names), len(self.names) + lev // 2 + 3))
            self.names.extend(f'k{lev}v{i}' for i in range(lev // 2 + 3))
        if rank:
            j = len(self.names)
            self.names.extend(['rankW', 'iv_rankW'])
            self.pairs.append((j, j + 1))
        self.ctx = (nmod_mpoly_ctx.get(self.names, prime, ordering='degrevlex') if prime
                    else fmpq_mpoly_ctx.get(self.names, ordering='degrevlex'))
        C = self.ctx
        P = {name: (C.gen(self.names.index(name)) if name in free
                    else C.constant(self.scalar(value))) for name, value in zip(labels, parameter_values)}
        for name, pol in parsed_relations.items():
            value = C.constant(0)
            for powers, coefficient in pol.terms():
                term = C.constant(self.scalar(str(coefficient)))
                for symbol, power in zip(symbols, powers):
                    if power:
                        term *= C.gen(self.names.index(symbol)) ** power
                value += term
            P[name] = value
        a, h, k, rr, tt = (P[name] for name in labels)
        r, t = (rr + tt, rr - tt) if strain_coordinates else (rr, tt)
        self.a = a
        H = [[0, h, k], [h, 0, 0], [k, 0, 0]]
        U = [[0, r, a * h + k], [t, 0, 0], [-a * h - k, 0, 0]]
        self.X = [C.constant(0) for _ in range(self.S.nunk)]
        harmonic_free = self.S.R.harmonic_basis()[2]
        for j, col in enumerate(self.S.cols):
            if col[1] > 2 or not self.cm[j]:
                continue
            if col[0] == 'chi':
                m = harmonic_free[col[2]]
                if col[1] == 1:
                    v = int(m == (0, 0, 1))
                else:
                    ii = [i for i in range(3) for _ in range(m[i])]
                    v = H[ii[0]][ii[1]]
                    if ii[0] == ii[1]:
                        v *= self.scalar(Fraction(1, 2))
            elif col[1] == 1:
                v = [0, a, 1][col[2]]
            else:
                v = U[col[2]][self.S.R.mons[col[3]].index(1)]
            self.X[j] = v if hasattr(v, 'compose') else C.constant(self.scalar(v))
        self.eqs = []
        self.stats = []
        self.kernel_coordinates = {}
        self.protected = [self.names.index(n) for n in self.free_parameters]
        self.protected += [j for pair in self.pairs for j in pair]

    def symbol(self, lev):
        if self.freea:
            return AllAModel.symbol(self, lev)
        M, piv, ci = InvariantModel.symbol(self, lev)
        self.symbol_denominators[lev] = sorted({str(M[i, j].denominator)
                                               for i in range(M.nrows())
                                               for j in range(M.ncols()) if M[i, j]})
        out = np.empty((M.nrows(), M.ncols()), dtype=object)
        for i in range(M.nrows()):
            for j in range(M.ncols()):
                out[i, j] = self.ctx.constant(self.scalar(M[i, j]))
        return out, piv, ci

    def eliminate(self, lev):
        self.eqs, self.X, count = tracked_eliminate(
            self.eqs, self.X, self.ctx, self.protected, self.pairs,
            self.pivot_records, lev)
        if self.span:
            while True:
                self.eqs = span_reduce(self.eqs, self.ctx, self.prime)
                self.eqs, self.X, n = tracked_eliminate(
                    self.eqs, self.X, self.ctx, self.protected, self.pairs,
                    self.pivot_records, lev)
                count += n
                if not n:
                    break
        return count

    def step(self, lev, compatibility_only=False):
        start = time.time()
        C = self.ctx
        zero = C.constant(0)
        red = lambda f: laurent_reduce(f, self.pairs, C)
        b = self.residual(lev)
        M, piv, ci = self.symbol(lev)
        rank, nc, nr = len(piv), len(ci), len(b)
        free = [j for j in range(nc) if j not in piv]
        self.kernel_coordinates[lev] = [
            dict(name=self.names[k], column=int(ci[j]), descriptor=list(self.S.cols[ci[j]]))
            for j, k in zip(free, self.kvars[lev])]
        if not compatibility_only:
            for j, k in zip(free, self.kvars[lev]):
                self.X[ci[j]] = C.gen(k)
            for i, p in enumerate(piv):
                value = -sum((red(M[i, nc + j] * b[j]) for j in range(nr)
                              if M[i, nc + j]), zero)
                value -= sum((red(M[i, j] * self.X[ci[j]]) for j in free
                              if M[i, j]), zero)
                self.X[ci[p]] = red(value)
        self.eqs.extend(red(sum((red(M[i, nc + j] * b[j]) for j in range(nr)
                                 if M[i, nc + j]), zero)) for i in range(rank, nr))
        if compatibility_only:
            self.X = [f if self.S.collev[j] <= 3 else zero for j, f in enumerate(self.X)]
        count = self.eliminate(lev)
        active = sorted({j for e in self.eqs for j, d in enumerate(e.degrees()) if d > 0})
        info = dict(level=lev, compatibility_only=compatibility_only,
                    equations=len(self.eqs), active=len(active), substitutions=count,
                    max_degree=max([int(e.total_degree()) for e in self.eqs] or [0]),
                    terms=sum(len(e) for e in self.eqs), Xterms=sum(len(f) for f in self.X),
                    seconds=time.time() - start)
        self.stats.append(info)
        print(json.dumps(info), flush=True)
        return info

    def use_rank_chart(self):
        target = self.ctx.gen(self.names.index('rankW'))
        self.eqs.append(self.ranktwo() - target)
        self.eliminate(3)
        remainder = laurent_reduce(self.ranktwo() - target, self.pairs, self.ctx)
        self.chart_substitution = {'description': 'W=rankW via explicit relation and optional unit pivot; see pivot_records',
                                   'substituted': not bool(remainder)}
        # If W is already constant (notably at a=0), retain W-rankW
        # as an equation. Together with rankW*iv_rankW=1 this is the
        # exact W localization, with no division by a nonexistent pivot.

    def export(self, stem):
        InvariantModel.export(self, stem)
        p = Path(stem + '.json')
        data = json.loads(p.read_text())
        data['invariant_chart'].update(
            low_parameter_names=self.free_parameters,
            independent_low_coordinates=self.free_parameters,
            auxiliary_low_coordinates=self.auxiliary_parameters,
            selected_parameter_chart=True,
            fixed_parameters=self.fixed_parameters,
            affine_coordinate_relations=self.coordinate_relations,
            physical_low_map=self.physical_low_map,
            low_parameter_note='Only low_parameter_names are free; fixed_parameters are exact rational values.',
            a_zero_covered=(not self.freea and Fraction(self.pars[0]) == 0),
            symbol_denominators=self.symbol_denominators,
            pivot_records=self.pivot_records,
            projection_note='Low parameters are protected from all affine substitutions.')
        # Keep parameters present even when equations happen not to depend on
        # them: then they are free in the projected solution locus.
        data['variables'] = list(dict.fromkeys(self.free_parameters + data['variables']))
        p.write_text(json.dumps(data, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=11)
    ap.add_argument('--pars', default='1,1,1,1,1', help='fixed/reference a,h,k,r,t')
    ap.add_argument('--free', default='h', help='physical low coordinates plus auxiliary affine coordinates, e.g. s,w')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--localize', default='', help='optional additional nonzero low parameters')
    ap.add_argument('--relations', default='', help='semicolon-separated affine maps, e.g. omega=2-s')
    ap.add_argument('--tag', default='param_h')
    ap.add_argument('--span', action='store_true')
    ap.add_argument('--allow-rankone', action='store_true')
    ap.add_argument('--stop-terms', type=int, default=1000000)
    args = ap.parse_args()
    free = [v for v in args.free.split(',') if v]
    localize = [v for v in args.localize.split(',') if v]
    relations = dict(item.split('=', 1) for item in args.relations.split(';') if item)
    M = ParametricModel(args.stage, args.pars.split(','), free, args.prime,
                        localize, rank=not args.allow_rankone, relations=relations)
    M.span = args.span
    for lev in (1, 2):
        assert not any(M.residual(lev))
    Path('swarm/X29/runs').mkdir(exist_ok=True)
    for lev in range(3, args.stage + 1):
        info = M.step(lev, compatibility_only=(lev == args.stage and lev >= 4))
        if lev == 3 and M.rankchart:
            M.use_rank_chart()
        M.export(f'swarm/X29/runs/{args.tag}_L{lev}')
        if info['terms'] + info['Xterms'] > args.stop_terms:
            print('Explicit term cap reached: this does not imply emptiness.', flush=True)
            break


if __name__ == '__main__':
    main()
