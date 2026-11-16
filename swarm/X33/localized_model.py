"""Second-transfer elimination on L!=0 or L=0 at X24's fixed second jet.

Run only through swarm/sw run X33, one bounded job at a time. All artifacts
stay under swarm/X33/. This module never changes model.py.

The nonzero branch uses ell=k3_6-4*k3_7-42 and ivell=1/ell. Polynomial
arithmetic is normalized modulo ell*ivell-1 after products and substitutions.
Every additional inverse must be a verified unit c*ell^r. The zero branch
sets k3_6=4*k3_7+42 and permits only nonzero constant determinants.

At stages8,9,10 respectively, eliminate six (or five on L=0) affine junk
coordinates of levels6,7,8. A selected-minor failure stops with a partial
checkpoint. This is a finite-stage algebraic reduction, not a field claim.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
import time

from flint import nmod_mpoly_ctx, fmpq_mpoly_ctx, nmod_mat, fmpq_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import Model, Series, choose_constant_pivot


class UnsafePivot(RuntimeError):
    pass


class LaurentSeries(Series):
    def __init__(self, ctx, degree, normalize):
        super().__init__(ctx, degree)
        self.normalize = normalize

    def add(self, *fields):
        result = {}
        for monomial, value in super().add(*fields).items():
            value = self.normalize(value)
            if value:
                result[monomial] = value
        return result

    def mul(self, first, second, n=None):
        degree = self.n if n is None else n
        result = {}
        zero = self.C.constant(0)
        for m, a in first.items():
            for k, b in second.items():
                if sum(m) + sum(k) > degree:
                    continue
                monomial = tuple(m[j] + k[j] for j in range(3))
                term = self.normalize(a * b)
                result[monomial] = self.normalize(result.get(monomial, zero) + term)
        return {m: value for m, value in result.items() if value}


class LocalizedModel(Model):
    def __init__(self, stage=10, prime=32003, branch="nonzero"):
        if stage < 8 or stage > 10:
            raise ValueError("This finite transfer reduction supports stages8..10 only")
        if branch not in ("nonzero", "zero"):
            raise ValueError("Unknown branch")
        self.branch = branch
        self.localization_steps = []
        self.pressure_reduction = None
        self.local_phase = "initializing"
        super().__init__(stage=stage, prime=prime, span=False,
                         compact=True, latest=True, gauge=True)
        self.skip_jet_export = True
        # Appending generators leaves the preallocated future kernel indices
        # unchanged. Renaming all polynomial state prevents mixed contexts.
        if branch == "nonzero":
            names = self.names + ["ell", "ivell"]
            ctx = self.make_context(names)
            def extend(poly):
                return ctx.from_dict({tuple(m) + (0, 0): c for m, c in poly.to_dict().items()})
            self.X = [extend(poly) for poly in self.X]
            self.eqs = [extend(poly) for poly in self.eqs]
            self.W = extend(self.W)
            self.chart_map = [extend(poly) for poly in self.chart_map]
            self.names, self.C = names, ctx
        self.update_unit_indices()
        ai, bi = self.names.index("k3_6"), self.names.index("k3_7")
        rhs = 4 * self.C.gen(bi) + 42
        if branch == "nonzero":
            rhs += self.C.gen(self.ell_index)
        self.apply_one(ai, rhs)
        self.substitutions.append({"variable": "k3_6", "rhs": str(rhs),
                                   "reason": "exact L-branch coordinate change"})
        self.local_phase = "initialized"

    def make_context(self, names):
        return (nmod_mpoly_ctx.get(names, self.prime, ordering="degrevlex") if self.prime
                else fmpq_mpoly_ctx.get(names, ordering="degrevlex"))

    def update_unit_indices(self):
        self.ell_index = self.names.index("ell") if self.branch == "nonzero" else None
        self.inverse_index = self.names.index("ivell") if self.branch == "nonzero" else None
        self.unit_relation=(self.C.gen(self.ell_index)*self.C.gen(self.inverse_index)-1
                            if self.branch == 'nonzero' else None)

    def normalize(self, poly):
        if not poly or self.branch == "zero":
            return poly
        if poly.degrees()[self.ell_index] <= 0 or poly.degrees()[self.inverse_index] <= 0:
            return poly
        # This monic one-element Groebner basis replaces ell*ivell by1.
        # Its remainder is exactly cancellation of the smaller exponent,
        # now performed by FLINT instead of per-term Python dictionaries.
        return poly % self.unit_relation

    def product(self, first, second):
        return self.normalize(first * second)

    def substitute_one(self, poly, index, rhs):
        if not poly or poly.degrees()[index] <= 0:
            return poly
        substitution=list(self.C.gens());substitution[index]=rhs
        # The unit generators are fixed, so composition descends to the
        # Laurent quotient. Normalize once after FLINT's exact C-level map.
        return self.normalize(poly.compose(*substitution))

    def apply_one(self, index, rhs):
        rhs = self.normalize(rhs)
        if rhs.degrees()[index] > 0:
            raise ValueError("Recursive substitution")
        self.X = [self.substitute_one(f, index, rhs) for f in self.X]
        self.eqs = [self.substitute_one(f, index, rhs) for f in self.eqs]
        self.W = self.substitute_one(self.W, index, rhs)
        self.chart_map = [self.substitute_one(f, index, rhs) for f in self.chart_map]

    def substitute_affine_group(self, poly, indices, values):
        if not poly or all(poly.degrees()[j] <= 0 for j in indices):
            return poly
        substitution=list(self.C.gens())
        for index,value in zip(indices,values):substitution[index]=value
        return self.normalize(poly.compose(*substitution))

    def apply_group(self, indices, values):
        assert all(all(value.degrees()[j] <= 0 for j in indices) for value in values)
        def substitute(poly):
            return self.substitute_affine_group(poly, indices, values)
        self.X = [substitute(poly) for poly in self.X]
        self.eqs = [substitute(poly) for poly in self.eqs]
        self.W = substitute(self.W)
        self.chart_map = [substitute(poly) for poly in self.chart_map]

    def eliminate(self, allowed=None):
        """The base model's constant pivots, with Laurent-safe substitution."""
        count = 0
        while True:
            self.eqs = [self.normalize(poly) for poly in self.eqs if self.normalize(poly)]
            best = choose_constant_pivot(self.eqs, len(self.names), allowed,
                                         (self.ell_index, self.inverse_index))
            if best is None:
                break
            _, ei, index, coefficient = best
            equation = self.eqs.pop(ei)
            rhs = self.normalize(-(equation - coefficient * self.C.gen(index)) / coefficient)
            self.apply_one(index, rhs)
            self.substitutions.append({"variable": self.names[index], "rhs": str(rhs),
                                       "reason": "nonzero constant pivot"})
            count += 1
        return count

    def residual(self, level):
        """Base division-free residual with canonical Laurent series products."""
        C = self.C
        R = LaurentSeries(C, level - 1, self.normalize)
        zero = C.constant(0)
        fields = self.unpack(level)
        pressure, B = fields["p"], fields["B"]
        gradp = R.grad(pressure)
        powers = [{(0, 0, 0): C.constant(1)}]
        for _ in range(1, level - 1):
            powers.append(R.mul(powers[-1], pressure, level - 2))
        profiles = {}
        for name in ("c", "d"):
            profiles[name] = R.add(*({m: self.product(value, term) for m, term in powers[k].items()}
                                     for k, value in fields[name].items() if k < len(powers)))
        F = R.dot(B, B)
        N = R.cross(gradp, B, level - 2)
        N = [R.add(N[j], R.mul(profiles["c"], B[j], level - 2)) for j in range(3)]
        J = R.curl(B)
        DF = R.mul(profiles["d"], F, level - 2)
        E1 = [R.add(R.mul(F, J[j], level - 2), N[j], R.mul(DF, B[j], level - 2))
              for j in range(3)]
        residual_fields = {"E1": E1, "E2": R.div(B),
                           "E3": R.dot(B, gradp, level - 1),
                           "Q": R.dot(N, R.grad(F), level - 2)}
        result = []
        for row_index in self.S.level_rows(level):
            kind, _, component, monomial_index = self.S.rows[row_index]
            field = residual_fields[kind][component] if kind == "E1" else residual_fields[kind]
            result.append(self.normalize(field.get(self.S.R.mons[monomial_index], zero)))
        return result

    def compress(self):
        polynomials = self.X + self.eqs + [self.W] + self.chart_map
        active = {j for f in polynomials if f for j, degree in enumerate(f.degrees()) if degree > 0}
        if self.branch == "nonzero":
            active.update((self.ell_index, self.inverse_index))
        newest = self.stats[-1]["level"] if self.stats else 5
        active.update(j for level, indices in self.kvars.items() if level > newest for j in indices)
        active = sorted(active)
        if len(active) == len(self.names):
            return
        names = [self.names[j] for j in active]
        new_index = {j: i for i, j in enumerate(active)}
        ctx = self.make_context(names)
        images = [ctx.gen(new_index[j]) if j in new_index else ctx.constant(0)
                  for j in range(len(self.names))]
        def convert(poly):
            # A generator renaming in FLINT avoids large Python term dictionaries.
            return poly.compose(*images)
        self.X = [convert(f) for f in self.X]
        self.eqs = [convert(f) for f in self.eqs]
        self.W = convert(self.W)
        self.chart_map = [convert(f) for f in self.chart_map]
        self.kvars = {level: [new_index[j] for j in indices if j in new_index]
                      for level, indices in self.kvars.items()}
        self.names, self.C = names, ctx
        self.update_unit_indices()
        print(json.dumps({"phase": "localized_compress", "variables": len(names)}), flush=True)

    def numeric_value(self, poly):
        """The test point ell=ivell=1, all other generators zero."""
        allowed = {self.ell_index, self.inverse_index} if self.branch == "nonzero" else set()
        result = self.scalar(0)
        for monomial, coefficient in poly.to_dict().items():
            if all(not degree or j in allowed for j, degree in enumerate(monomial)):
                result += coefficient
        return int(result) % self.prime if self.prime else result

    def pivots(self, rows):
        matrix = nmod_mat(rows, self.prime) if self.prime else fmpq_mat(rows)
        reduced, rank = matrix.rref()
        pivots = []
        for i in range(rank):
            pivots.append(next(j for j in range(matrix.ncols()) if reduced[i, j]))
        return pivots

    def determinant(self, matrix):
        """Division-free exterior determinant, normalized after each product."""
        n = len(matrix)
        if n == 0:
            return self.C.constant(1)
        states = {(): self.C.constant(1)}
        for column in range(n):
            new = {}
            for subset, value in states.items():
                for row in range(n):
                    if row in subset or not matrix[row][column]:
                        continue
                    sign = -1 if sum(old > row for old in subset) % 2 else 1
                    key = tuple(sorted(subset + (row,)))
                    term = self.product(value, matrix[row][column])
                    new[key] = self.normalize(new.get(key, self.C.constant(0)) + sign * term)
            states = {key: value for key, value in new.items() if value}
        return states.get(tuple(range(n)), self.C.constant(0))

    def inverse_unit(self, polynomial):
        polynomial = self.normalize(polynomial)
        terms = polynomial.to_dict()
        if len(terms) != 1:
            raise UnsafePivot(f"Selected determinant is not a single permitted unit: {polynomial}")
        monomial, coefficient = next(iter(terms.items()))
        if not coefficient:
            raise UnsafePivot("Zero determinant")
        if self.branch == "zero":
            if any(monomial):
                raise UnsafePivot(f"Zero branch needs a constant determinant: {polynomial}")
            inverse = self.C.constant(1) / coefficient
            power = 0
        else:
            if any(degree and j not in (self.ell_index, self.inverse_index)
                   for j, degree in enumerate(monomial)):
                raise UnsafePivot(f"Determinant would require a new guard: {polynomial}")
            power = int(monomial[self.ell_index] - monomial[self.inverse_index])
            variable = self.inverse_index if power >= 0 else self.ell_index
            inverse = self.C.gen(variable) ** abs(power) / coefficient
        assert self.product(polynomial, inverse) == self.C.constant(1)
        return inverse, {"constant": str(coefficient), "ell_power": power}

    def eliminate_second_transfer(self, level):
        started = time.time()
        n = level - 2
        target = 6 if self.branch == "nonzero" else 5
        eliminated = {entry["variable"] for entry in self.substitutions}
        group = [j for j, name in enumerate(self.names)
                 if name.startswith(f"k{n}_") and name not in eliminated]
        expected = 7 if n == 6 else 6
        if len(group) != expected:
            raise UnsafePivot(f"Unexpected surviving level{n} group: {[self.names[j] for j in group]}")
        matrix, row_indices = [], []
        for i, equation in enumerate(self.eqs):
            row = [self.normalize(equation.derivative(j)) for j in group]
            if not any(row):
                continue
            if any(any(entry.degrees()[j] > 0 for j in group) for entry in row if entry):
                raise UnsafePivot("Target group is not jointly affine")
            matrix.append(row)
            row_indices.append(i)
        numeric = [[self.numeric_value(entry) for entry in row] for row in matrix]
        if not numeric:
            raise UnsafePivot("Empty second-transfer matrix")
        columns = self.pivots(numeric)
        if len(columns) != target:
            raise UnsafePivot(f"Expected rank{target} at test point, found{len(columns)}")
        rows = self.pivots([[numeric[i][j] for i in range(len(numeric))] for j in columns])
        if len(rows) != target:
            raise UnsafePivot("Selected columns did not retain expected row rank")
        square = [[matrix[i][j] for j in columns] for i in rows]
        determinant = self.determinant(square)
        inverse, unit = self.inverse_unit(determinant)
        indices = [group[j] for j in columns]
        selected_equations = [row_indices[i] for i in rows]
        print(json.dumps({"phase": "verified_local_pivot", "stage": level,
                          "rank": target, "unit": unit,
                          "selected_rows": selected_equations,
                          "selected_variables": [self.names[j] for j in indices]}), flush=True)
        # adj(A)[j,i] is the cofactor obtained by removing row i, column j.
        adjugate = [[self.C.constant(0) for _ in range(target)] for _ in range(target)]
        for j in range(target):
            for i in range(target):
                minor = [[square[r][c] for c in range(target) if c != j]
                         for r in range(target) if r != i]
                adjugate[j][i] = (-1 if (i + j) % 2 else 1) * self.determinant(minor)
        for i in range(target):
            for j in range(target):
                value = self.normalize(sum((self.product(square[i][k], adjugate[k][j])
                                            for k in range(target)), self.C.constant(0)))
                assert value == (determinant if i == j else self.C.constant(0)), "Adjugate identity failed"
        constants = []
        for equation_index in selected_equations:
            terms = {m: c for m, c in self.eqs[equation_index].to_dict().items()
                     if all(m[j] == 0 for j in indices)}
            constants.append(self.C.from_dict(terms))
        values = []
        for row in adjugate:
            numerator = self.normalize(sum((self.product(a, b) for a, b in zip(row, constants)),
                                           self.C.constant(0)))
            values.append(-self.product(numerator, inverse))
        assert all(all(value.degrees()[j] <= 0 for j in indices) for value in values)
        for equation_index in selected_equations:
            assert not self.substitute_affine_group(self.eqs[equation_index], indices, values), \
                "Selected affine equation did not vanish after inversion"
        self.apply_group(indices, values)
        for j, value in zip(indices, values):
            self.substitutions.append({"variable": self.names[j], "rhs": str(value),
                                       "reason": f"second transfer at stage{level}, determinant {determinant}"})
        self.eqs = [self.normalize(equation) for equation in self.eqs if self.normalize(equation)]
        remaining = [j for j in group if j not in indices]
        # The residual compatibility must not still depend on the remaining
        # kernel directions of this affine matrix.
        assert all(not equation.derivative(j) for equation in self.eqs for j in remaining), \
            "An expected homogeneous tail is not in the matrix kernel"
        record = {"stage": level, "source_level": n, "rank": target,
                  "matrix_shape": [len(matrix), len(group)],
                  "selected_rows": selected_equations,
                  "selected_variables": [self.names[j] for j in indices],
                  "surviving_group": [self.names[j] for j in remaining],
                  "determinant": str(determinant), "unit": unit,
                  "adjugate_identity_verified": True,
                  "selected_equations_verified": True,
                  "equations_after_elimination": len(self.eqs),
                  "terms_after_elimination": sum(len(f) for f in self.eqs),
                  "seconds": round(time.time() - started, 3)}
        self.localization_steps.append(record)
        self.stats[-1]["second_transfer"] = record
        print(json.dumps({"phase": "second_transfer_eliminated", **record}), flush=True)

    def eliminate_pressure_fourth(self):
        """Use a verified Laurent-unit row for the final pressure survivor.

        The direct theorem proves a nonzero constant in a specific quotient
        basis. If this implementation's row basis has no individual unit,
        retain the already valid 25-variable presentation without a new guard.
        """
        eliminated = {entry['variable'] for entry in self.substitutions}
        group = [j for j, name in enumerate(self.names)
                 if name.startswith('k6_') and name not in eliminated]
        if self.branch == 'zero':
            group = [j for j in group if self.names[j] == 'k6_11']
        if len(group) != 1:
            raise UnsafePivot('Unexpected final pressure-survivor group')
        index = group[0]
        best = None
        for row, equation in enumerate(self.eqs):
            coefficient = self.normalize(equation.derivative(index))
            if not coefficient:
                continue
            if equation.degrees()[index] != 1:
                raise UnsafePivot('Pressure coordinate is not affine')
            try:
                inverse, unit = self.inverse_unit(coefficient)
            except UnsafePivot:
                continue
            if best is None or len(equation) < best[0]:
                best = len(equation), row, coefficient, inverse, unit
        if best is None:
            self.pressure_reduction = {'performed': False,
                'reason': 'No individual permitted-unit row; retained valid intermediate core.'}
            print('PRESSURE_REDUCTION_SKIPPED', flush=True)
            return
        _, row, coefficient, inverse, unit = best
        equation = self.eqs[row]
        rhs = self.product(-self.normalize(equation-coefficient*self.C.gen(index)), inverse)
        assert not self.substitute_one(equation, index, rhs)
        self.apply_one(index, rhs)
        self.eqs = [self.normalize(equation) for equation in self.eqs if self.normalize(equation)]
        self.substitutions.append({'variable': self.names[index], 'rhs': str(rhs),
                                   'reason': 'verified final pressure fourth-transfer unit pivot'})
        self.pressure_reduction = {'performed': True, 'variable': self.names[index],
            'row': row, 'coefficient': str(coefficient), 'unit': unit,
            'selected_equation_verified': True, 'remaining_equations': len(self.eqs)}
        print('PRESSURE_REDUCTION_VERIFIED', json.dumps(self.pressure_reduction), flush=True)

    def step(self, level, final=False):
        self.local_phase = f"ordinary stage{level}"
        super().step(level, final)
        if level >= 8:
            self.local_phase = f"second transfer at stage{level}"
            self.eliminate_second_transfer(level)
        if level == 10:
            self.local_phase = 'pressure fourth transfer at stage10'
            self.eliminate_pressure_fourth()
        self.local_phase = f"completed stage{level}"

    def export(self, tag):
        original = self.eqs
        export_equations = []
        for equation in original:
            equation = self.normalize(equation)
            if not equation:
                continue
            if self.branch == "nonzero":
                # Clearing Laurent denominators multiplies by a unit only.
                power = max(int(m[self.inverse_index]) for m in equation.monoms())
                equation = self.product(equation, self.C.gen(self.ell_index) ** power)
                common = min(int(m[self.ell_index]) for m in equation.monoms())
                if common:
                    terms = {}
                    for monomial, coefficient in equation.to_dict().items():
                        key = list(monomial)
                        key[self.ell_index] -= common
                        terms[tuple(key)] = coefficient
                    equation = self.C.from_dict(terms)
            export_equations.append(equation)
        if self.branch == "nonzero":
            export_equations.append(self.C.gen(self.ell_index) * self.C.gen(self.inverse_index) - 1)
        try:
            self.eqs = export_equations
            super().export(tag)
            path = HERE / "runs" / f"{tag}.json"
            data = json.loads(path.read_text())
            data["format"] = "X33 L-branch localized MHS polynomial system v1"
            data["branch"] = "generic" if self.branch == "nonzero" else "zero"
            data["branch_scope"] = ("Only L=k3_6-4*k3_7-42 !=0, explicitly imposed by ell*ivell-1; L=0 is a separate branch."
                                    if self.branch == "nonzero" else
                                    "Only L=k3_6-4*k3_7-42 =0, imposed by exact substitution k3_6=4*k3_7+42.")
            data["localization"] = {"branch": self.branch,
                                    "original_polynomial": "k3_6-4*k3_7-42",
                                    "substitution": "k3_6=ell+4*k3_7+42" if self.branch == "nonzero"
                                                    else "k3_6=4*k3_7+42",
                                    "guard": "ell*ivell-1=0" if self.branch == "nonzero" else "none",
                                    "inverse_only_of": "ell" if self.branch == "nonzero" else "nonzero constants",
                                    "phase": self.local_phase,
                                    "steps": self.localization_steps,
                                    "denominators_cleared_by_units": True}
            data["minor_guard"] = ("Only L!=0, explicitly imposed by ell*ivell-1. No X24 high-block minor."
                                   if self.branch == "nonzero" else
                                   "L=0 imposed by substitution. All subsequent inverses are nonzero constants.")
            data["limits"] = ("Finite jets only, restricted to the indicated L branch. "
                              "All selected determinant and adjugate identities are verified exactly in the coefficient field.")
            active = data["variables"]
            data["physical_variable_count"] = len(active) - int("ivell" in active)
            data["localized_equation_count_without_inverse_guard"] = len(export_equations) - int(self.branch == "nonzero")
            data['pressure_fourth_elimination'] = self.pressure_reduction
            raw = json.dumps(data, indent=2) + "\n"
            if len(raw.encode()) >= 1_800_000:
                raise ValueError("Localized manifest exceeds lane file limit")
            path.write_text(raw)
        finally:
            self.eqs = original


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prime", type=int, default=32003)
    ap.add_argument("--stage", type=int, default=10)
    ap.add_argument("--branch", choices=("nonzero", "zero"), default="nonzero")
    ap.add_argument("--tag")
    ap.add_argument("--no-compress", action="store_true")
    ap.add_argument("--export-jets", action="store_true")
    args = ap.parse_args(argv)
    tag = args.tag or f"localized_{args.branch}_p{args.prime}"
    if re.fullmatch(r"[A-Za-z0-9_.-]+", tag) is None or ".." in tag:
        raise ValueError("Unsafe tag")
    started = time.time()
    model = LocalizedModel(args.stage, args.prime, args.branch)
    model.skip_jet_export = not args.export_jets
    for level in (3, 4, 5):
        assert not any(model.residual(level)), "Low chart identity failure"
    print("LOCALIZED_CHART_IDENTITY_PASS", args.branch, args.prime, flush=True)
    for level in range(6, args.stage + 1):
        try:
            model.step(level, final=level == args.stage)
        except UnsafePivot as exc:
            model.local_phase = f"stopped at stage{level}: {exc}"
            model.export(f"{tag}_partial_L{level}")
            print("STOPPED_UNSAFE_PIVOT", str(exc), flush=True)
            return 2
        if not args.no_compress:
            model.compress()
        model.export(f"{tag}_L{level}")
    print("LOCALIZED_GENERATION_DONE", json.dumps({"branch": args.branch, "prime": args.prime,
                                                  "stage": args.stage, "equations": len(model.eqs),
                                                  "seconds": round(time.time() - started, 3)}), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
