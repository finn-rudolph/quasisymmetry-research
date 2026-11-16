"""Exactly remove a constant pressure pivot from completed zero-branch inputs.

Run only through swarm/sw run X33. Reads saved stage10 polynomials; does not
regenerate high jets or launch solvers. Every source part hash is recorded.
"""
import argparse
import hashlib
import json
from pathlib import Path
from flint import nmod_mpoly_ctx
from localized_model import LocalizedModel
from export_solver import input_strings, read_polynomial, main as solver_export

HERE = Path(__file__).resolve().parent


def load_completed_zero(source):
    data = json.loads(source.read_text())
    prime = data['prime']
    assert data['branch'] == 'zero' and data['stage'] == 10 and data['prime'] == prime
    assert data['localization']['phase'] == 'completed stage10'
    model = LocalizedModel.__new__(LocalizedModel)
    model.branch, model.prime, model.stage = 'zero', prime, 10
    model.names = data['all_variables']
    model.C = nmod_mpoly_ctx.get(model.names, prime, ordering='degrevlex')
    model.update_unit_indices()
    indices = {name: i for i, name in enumerate(model.names)}
    def parse(text):
        return read_polynomial(text, set(model.names), indices, {}, prime, model.C)
    files = []
    model.eqs = [parse(text) for text in input_strings(source, data, files)]
    model.W = parse(data['ranktwo'])
    model.X, model.chart_map, model.substitutions = [], [], []
    model.stats = data['stats']
    model.kernel_coordinates = data['kernel_coordinates']
    model.fix = data['fixed']
    model.compact, model.latest, model.gauge = data['compact'], data['latest'], data['pressure_gauge']
    model.skip_jet_export = True
    model.local_phase = 'completed stage10'
    model.localization_steps = data['localization']['steps']
    model.pressure_reduction = data.get('pressure_fourth_elimination')
    return model, data, files


def process(prime):
    source = HERE / 'runs' / f'reduced_zero_fast_p{prime}_L10.json'
    model, data, files = load_completed_zero(source)
    assert data['prime'] == prime and data['localized_equation_count_without_inverse_guard'] == 30
    model.eliminate_pressure_fourth()
    assert model.pressure_reduction['performed']
    assert model.pressure_reduction['unit']['ell_power'] == 0
    assert len(model.eqs) == 29
    tag = f'reduced_zero_pressure_p{prime}'
    model.export(tag + '_L10')
    target = HERE / 'runs' / (tag + '_L10.json')
    updated = json.loads(target.read_text())
    updated['pressure_postprocess_provenance'] = {
        'source': str(source.relative_to(HERE)),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'equation_source_parts': files,
        'meaning': 'One reversible nonzero constant affine pivot; no new guard.'}
    assert updated['physical_variable_count'] == 25
    target.write_text(json.dumps(updated, indent=2) + '\n')
    solver_export([str(target), '--tag', tag, '--output-dir',
                   str(HERE / 'cluster' / 'generated_reduced')])
    print('PRESSURE_POSTPROCESS_PASS', prime, model.pressure_reduction, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--primes', default='32003,32009')
    args = parser.parse_args()
    for prime in map(int, args.primes.split(',')):
        process(prime)
