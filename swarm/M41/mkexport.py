"""M41: regenerate an M31 export (raw (AX) conditions over Q, swarm/M31/qexp.py) into a path of one's choice.
usage (repository root): python swarm/M41/mkexport.py iia|i|iib OUT.json
  iia: qexp --L 10 --h0 sym --g0 sym --s0 0        (= swarm/M31/runs/iia_L10.json, 9 s)
  i:   qexp --L 10 --h0 sym --g0 sym --s0 sym      (= swarm/M31/runs/i3_L10.json, 30 s)
  iib: qexp --L 9 --n2zero 1                       (= swarm/M31/runs/iib_L9.json, 1 s)
Prints the sha256 of the file (compare with the local copies: swarm/M41/NOTES.md)."""
import sys, os, time, hashlib
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M31')))
from qexp import QEng

SPEC = {'iia': (10, 'sym', 'sym', '0', False), 'i': (10, 'sym', 'sym', 'sym', False), 'iib': (9, 'sym', 'sym', '0', True)}
part, out = sys.argv[1], sys.argv[2]
L, h0, g0, s0, n2 = SPEC[part]
t0 = time.time()
E = QEng(L, h0, g0, s0, n2zero=n2, verbose=False)
for w in range(5, L + 1):
    E.solve_stage(w)
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
E.dump(out, extra=dict(h0=h0, g0=g0, s0=s0, n2zero=int(n2)))
print('mkexport %s: %d conditions -> %s, sha256 %s (%.1fs)' % (part, len(E.conditions), out,
      hashlib.sha256(open(out, 'rb').read()).hexdigest()[:16], time.time() - t0), flush=True)
