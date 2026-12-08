"""M166: per-variable degrees of the six generators (numerators) at given constants."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brief"))
import gens
spec = sys.argv[1] if len(sys.argv) > 1 else "dl=1"
spec = spec if spec.startswith("rand:") else {kv.split("=")[0]: kv.split("=")[1] for kv in spec.split(",")}
S, R = gens.six(spec)
for k in gens.NAMES:
    num, sh = R[k]
    degs = [num.degrees()[i] for i in range(len(S.names))]
    print("%-4s terms %5d tdeg %2d shift %s degs %s" % (k, len(num), num.total_degree(), sh, dict(zip(S.names, degs))))
