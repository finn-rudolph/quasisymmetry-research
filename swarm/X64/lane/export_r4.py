"""Export the exact reduced polynomials before the numerical compiler of M126."""
import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'M126_code'))
import r4_test


def encode(poly):
    return [[c.numerator, c.denominator, list(m)] for m, c in poly.d.items()]


if __name__ == '__main__':
    r4_test.compile_poly = encode
    with tempfile.TemporaryDirectory(dir=ROOT) as work:
        r4_test.CACHE = os.path.join(work, 'unused.pkl')
        reduced = r4_test.prepare()
    (ROOT / 'r4_exact.json').write_text(json.dumps(reduced, separators=(',', ':')) + '\n')
    print({k: len(v) for k, v in reduced.items()})
