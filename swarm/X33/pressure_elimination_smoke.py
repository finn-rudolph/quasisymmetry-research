"""Exercise the final pressure-unit elimination on a cheap restricted model.

Not an input for the full problem: after stage6, all remaining low chart
coordinates other than ell are fixed to zero. No solver is run.
"""
from localized_model import LocalizedModel

model = LocalizedModel(stage=10, prime=32003, branch='nonzero')
model.skip_jet_export = True
model.step(6)
eliminated = {record['variable'] for record in model.substitutions}
for index, name in enumerate(model.names):
    if name.startswith(('k3_', 'k4_', 'k5_')) and name not in eliminated:
        model.apply_one(index, model.C.constant(0))
model.compress()
for level in range(7, 11):
    model.step(level, final=level == 10)
    model.compress()
assert model.pressure_reduction['performed']
assert model.pressure_reduction['selected_equation_verified']
print('PRESSURE_FINAL_ELIMINATION_SMOKE_PASS', model.pressure_reduction, flush=True)
