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
    from model import Model
    results = []
    for discard in (False, True):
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
    print('TERMINAL_JET_DISPOSAL_PASS', json.dumps({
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
