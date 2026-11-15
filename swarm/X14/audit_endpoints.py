"""Independent general-equation checks of the three failed K18 endpoints."""
import json
import sys
import time
from decimal import Decimal
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path('swarm/X1').resolve()))
from decimal_tower import DecimalTower

for seed in (2018, 3018, 4018):
    source = Path(f'swarm/X14/runs/decimal_N5_K18_pl1_s{seed}.json')
    saved = json.loads(source.read_text())
    assert saved['status'] != 'converged', (source, saved['status'])
    started = time.monotonic()
    tower = DecimalTower(5, 18, False, saved.get('infl', False), digits=300)
    x = np.array([Decimal(value) for value in saved['xf']], dtype=object)
    residual, _ = tower.residual(x)
    largest = max(abs(value) for value in residual)
    assert largest > 1, (source, largest)
    print(json.dumps(dict(source=str(source), status=saved['status'],
                          general_rows=len(residual), digits=300,
                          rawmax=str(largest), seconds=time.monotonic()-started)),
          flush=True)
print('All three saved K18 endpoints remain nonzeros of the general system.',
      flush=True)
