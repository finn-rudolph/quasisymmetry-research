"""M276. Check that the circle condition I2 = n is really imposed in a circle-wave run.

Run from the repository root:  swarm/sw run M276 swarm/M276/i2check.py MODE

circlelift.py and the scripts built on it set I2 = n after the unit-pivot elimination of circlewave.py.  That is
the circle condition (zero torsion of the background) only if the elimination has not already solved I2 from one
of the equations.  This script runs circlewave.py for MODE and prints which constants were solved and whether I2
is among them.  (For x1=0,-1 it is: there I2 = n v/2 + 3n/4 + pp/(2n) and the condition I2 = n was not imposed
by circlelift.py.)
Nothing is written to disk.
"""
import contextlib
import io
import sys

sys.path.insert(0, "swarm/M276")
mode = sys.argv[1]
with contextlib.redirect_stdout(io.StringIO()):
    import circlewave as W  # noqa: E402

names = [t for t, _, _ in W.solved]
left_vars = sorted({t for _, f in W.left for t, e in zip(W.names, f.degrees()) if e})
print("i2check %s: solved %d constants %s | equations left %d in %s | I2 solved: %s"
      % (mode, len(names), names, len(W.left), left_vars, "I2" in names))
