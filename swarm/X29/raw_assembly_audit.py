"""Independent L11 invariant raw-equation assembly audit at two primes.

Run through swarm/sw run X29. No elimination or solver is performed.
X29/X12 factorial assembly is compared with M16's independent harmonic
recurrence and truncated polynomial convolution on arbitrary raw jets.
"""
import hashlib
import json
from pathlib import Path
import time
import numpy as np

from inv_model import InvariantModel
from vj import Stage


def scalar(f):
    assert f.is_constant()
    return int(f.coefficient(0)) if f else 0


started = time.time()
stage = 11
records = []
for prime in (32003, 32009):
    # This normalized a=0 two-jet has nonzero strain. Only stages one
    # and two are expected to vanish; the higher raw coefficients below
    # are arbitrary and are not claimed to define a solution jet.
    pars = ['0', '2', '1', '-1', '3']
    model = InvariantModel(stage, pars, prime=prime)
    reference = Stage(stage, prime)
    assert model.S.rows == reference.rows and model.S.cols == reference.cols
    initial = np.array([scalar(f) for f in model.X], dtype=np.int64)
    rng = np.random.default_rng(prime + 29011)
    for kind in ('all_invariant_raw', 'a0_normalized_low2_random_tail'):
        raw = rng.integers(0, prime, size=model.S.nunk, dtype=np.int64)
        raw[~model.cm] = 0
        if kind.startswith('a0'):
            raw[model.S.collev <= 2] = initial[model.S.collev <= 2]
        model.X = [model.ctx.constant(int(v)) for v in raw]
        ref = reference.residual(raw)
        checked = 0
        for lev in range(1, stage+1):
            got = np.array([scalar(f) for f in model.residual(lev)], dtype=np.int64)
            expected = ref[(model.S.rowlev == lev) & model.rm]
            assert np.array_equal(got, expected), (prime, kind, lev)
            checked += len(got)
        assert not ref[~model.rm].any(), (prime, kind, 'anti-invariant rows')
        if kind.startswith('a0'):
            assert not ref[reference.rowlev <= 2].any()
        record = dict(prime=prime, stage=stage, sample=kind,
                      compared_invariant_rows=checked,
                      zero_anti_invariant_rows=int((~model.rm).sum()),
                      total_equation_rows=reference.neq,
                      columns=reference.nunk,
                      initialized_second_jet=pars if kind.startswith('a0') else None,
                      all_rows_match=True,
                      low_stages_1_2_zero=True if kind.startswith('a0') else None)
        records.append(record)
        print(json.dumps(record), flush=True)

sources = ['swarm/X29/inv_model.py', 'swarm/X12/rational.py', 'swarm/M16/vj.py']
data = dict(stage=stage, checks=records,
            source_sha256={path: hashlib.sha256(Path(path).read_bytes()).hexdigest()
                           for path in sources},
            evidence='Exact finite-field comparisons at deterministic random raw invariant jets',
            limitation='Tests raw assembly and parity only, not arbitrary ideal equivalence or existence',
            seconds=time.time()-started)
Path('swarm/X29/runs/raw_assembly_audit.json').write_text(json.dumps(data, indent=2))
print('ALL L11 RAW ASSEMBLY AUDITS PASSED', data['seconds'], flush=True)
