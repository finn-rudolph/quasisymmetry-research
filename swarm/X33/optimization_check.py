"""Bounded exact checks for context conversion and terminal-jet disposal.

Invoke only through swarm/sw run X33. No artifacts outside this lane.
"""
import json
from flint import nmod_mpoly_ctx, fmpq_mpoly_ctx


def context_check():
    for prime in (0, 32003, 32009):
        old = (nmod_mpoly_ctx.get(['x', 'y', 'z'], prime, ordering='degrevlex')
               if prime else fmpq_mpoly_ctx.get(['x', 'y', 'z'], ordering='degrevlex'))
        new = (nmod_mpoly_ctx.get(['z', 'x'], prime, ordering='degrevlex')
               if prime else fmpq_mpoly_ctx.get(['z', 'x'], ordering='degrevlex'))
        x, y, z = old.gens()
        f = x**4*z**2+3*x*z+7
        expected = new.from_dict({(m[2], m[0]): c for m, c in f.to_dict().items()})
        actual = f.compose(new.gen(1), new.constant(0), new.gen(0))
        assert actual == expected
        assert old.constant(0).compose(new.gen(1), new.constant(0), new.gen(0)) == new.constant(0)
        print('CROSS_CONTEXT_COMPOSE_PASS', prime, flush=True)


def terminal_check():
    import model as model_module
    from model import Model
    optimized_pivot = model_module.choose_constant_pivot
    def reference_pivot(equations, variable_count, allowed=None, excluded=()):
        best = None
        for ei, equation in enumerate(equations):
            terms = equation.to_dict()
            candidates, bad = {}, set()
            for monomial, coefficient in terms.items():
                support = [j for j, degree in enumerate(monomial) if degree]
                if len(support) == 1 and monomial[support[0]] == 1:
                    candidates[support[0]] = coefficient
                else:
                    bad.update(support)
            for j, coefficient in candidates.items():
                if j in bad or j in excluded or (allowed is not None and j not in allowed):
                    continue
                key = len(terms), -j
                if best is None or key < best[0]:
                    best = key, ei, j, coefficient
        return best
    results = []
    for discard in (False, True):
        model_module.choose_constant_pivot = optimized_pivot if discard else reference_pivot
        model = Model(stage=10, prime=32003, span=False, compact=True,
                      latest=True, gauge=True, fix={f'k3_{j}': 0 for j in range(1, 10)})
        model.skip_jet_export = discard
        for level in range(6, 11):
            model.step(level, final=level == 10)
        results.append({'equations': [str(f) for f in model.eqs], 'W': str(model.W),
                        'names': model.names, 'substitutions': model.substitutions,
                        'jet_terms': sum(len(f) for f in model.X)})
    left, right = results
    for key in ('equations', 'W', 'names', 'substitutions'):
        assert left[key] == right[key], key
    assert left['jet_terms'] > 0 and right['jet_terms'] == 0
    model_module.choose_constant_pivot = optimized_pivot
    print('TERMINAL_JET_DISPOSAL_AND_PIVOT_PASS', json.dumps({
        'equations': len(left['equations']), 'old_jet_terms': left['jet_terms'],
        'new_jet_terms': right['jet_terms']}), flush=True)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--context-only', action='store_true')
    args = ap.parse_args()
    context_check()
    if not args.context_only:
        terminal_check()
