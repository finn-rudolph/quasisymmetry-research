"""M141: write X31's F_p-points (census coordinates) as a survivors JSON, for controls (lift.py, jac.py, classify.py)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import x31
p = int(sys.argv[1])
keys = ('k0', 'P1', 'T0', 'nu', 'b20', 'b02', 'I2', 'pp', 'c30', 'c12', 'j2', 'I4')
pts = x31.enumerate_points(p)
out = {'survivors': [dict(zip(keys, k)) for k in sorted(pts)]}
Path(sys.argv[2]).write_text(json.dumps(out))
print(len(pts), 'points')
