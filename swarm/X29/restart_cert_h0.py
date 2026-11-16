"""Build the exact h=0, W=-2 fiber before high-order expansions.

Only run through swarm/sw run X29.  This is an explicitly restricted
rank-invariant fiber, not a rewrite of the entire h=0 second-jet slice.
No unspecified polynomial is inverted.  All affine pivots use nonzero
constants and are recorded by the existing ParametricModel exporter.
"""
import argparse
from fractions import Fraction
import json
import re
from pathlib import Path

from parametric_model import ParametricModel


class FixedRankModel(ParametricModel):
    def __init__(self, L, pars, rank_value='-2', prime=0):
        # Deliberately omit the W and inverse-W variables.  W is imposed
        # directly as a true-fiber equation after the full level-3 solve.
        super().__init__(L, pars, [], prime=prime, localize=(), rank=False)
        self.rank_value = str(rank_value)
        self.fixed_rank = self.ctx.constant(self.scalar(rank_value))
        if not self.fixed_rank:
            raise ValueError('This driver covers only a nonzero fixed W.')
        self.fixed_rank_imposed = False
        self.rankchart = True
        self.rank_audits = []

    def use_rank_chart(self):
        assert not self.fixed_rank_imposed
        original_relation = self.ranktwo() - self.fixed_rank
        self.eqs.append(original_relation)
        before = len(self.pivot_records)
        self.eliminate(3)
        assert self.ranktwo() == self.fixed_rank
        self.fixed_rank_imposed = True
        self.chart_substitution = dict(
            description='True fixed-W fiber imposed at level 3; constant affine elimination only',
            fixed_rank_value=self.rank_value,
            defining_relation_before_elimination=str(original_relation),
            initial_fiber_pivots=self.pivot_records[before:],
            all_fiber_pivot_coefficients_constant=all(
                Fraction(p['coefficient']) != 0
                for p in self.pivot_records[before:]))

    def export(self, stem):
        if self.fixed_rank_imposed:
            assert self.ranktwo() == self.fixed_rank
        super().export(stem)
        path = Path(stem + '.json')
        data = json.loads(path.read_text())
        data['fixed_rank_fiber'] = dict(
            W=self.rank_value, imposed_after_full_level=3,
            ranktwo_identity_verified=(self.ranktwo() == self.fixed_rank),
            excluded_components='Every W value other than the displayed one is outside this fiber.',
            nonzero_rank_guard_automatic=True,
            no_polynomial_localization=True,
            coefficient_ring='Q' if not self.prime else f'F_{self.prime}',
            early_raw_equation_audits=self.rank_audits)
        data['invariant_chart']['fixed_rank_value'] = self.rank_value
        data['invariant_chart']['projection_note'] += (
            ' In addition W is fixed to '+self.rank_value+'; other W fibers are not covered.')
        path.write_text(json.dumps(data, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=11)
    ap.add_argument('--prime', type=int, default=0)
    ap.add_argument('--tag', default='restart_cert_h0_Wm2_Q')
    ap.add_argument('--stop-terms', type=int, default=3000000)
    ap.add_argument('--full-final', action='store_true')
    args = ap.parse_args()
    assert re.fullmatch(r'restart_cert_[A-Za-z0-9_.-]+', args.tag)
    M = FixedRankModel(args.stage, ['1','0','1','1','1'], prime=args.prime)
    M.span = True
    for level in (1, 2):
        assert not any(M.residual(level))
    for level in range(3, args.stage + 1):
        final_compat = level == args.stage and level >= 4 and not args.full_final
        info = M.step(level, compatibility_only=final_compat)
        if level == 3:
            M.use_rank_chart()
        assert M.ranktwo() == M.fixed_rank
        # At the unobstructed small levels every raw row should vanish
        # identically, not merely after a Groebner reduction.
        if level <= 6 and not final_compat:
            counts = [len(M.residual(j)) for j in range(1, level+1)]
            assert all(not any(M.residual(j)) for j in range(1, level+1))
            M.rank_audits.append(dict(level=level, raw_rows=sum(counts),
                                     every_original_retained_row_zero=True,
                                     W_equals_fixed_value=True))
        M.export(f'swarm/X29/runs/{args.tag}_L{level}')
        if info['terms'] + info['Xterms'] > args.stop_terms:
            print('Explicit term cap: no solvability conclusion.', flush=True)
            break


if __name__ == '__main__':
    main()
