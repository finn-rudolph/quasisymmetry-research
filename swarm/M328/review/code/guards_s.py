"""M328 referee. Guard closure in the independent chart: for each guard polynomial q(g), the first primes p = 1 mod 4
(from a list) where q has a root g0 that is a square, T0 = sqrt(g0); run wchk.py 5 t:T0 + sym p full (ELIM=1):
all parts of R,Q,C,M,N through order 5 at both ends, n symbolic.  Prints one verdict line per root tested.
usage: guards_s.py primes_csv nprimes"""
import sys, os, subprocess
from flint import nmod_poly
from fractions import Fraction
QS = {"2g-1": [-1, 2], "g+1": [1, 1], "14g+1": [1, 14], "2g+1": [1, 2], "4g+1": [1, 4], "6g+1": [1, 6],
      "7g+1": [1, 7], "28g^2-21g-8": [-8, -21, 28], "362g^4-15g^3+33g^2-25g-3": [-3, -25, 33, -15, 362],
      "6g^2+115g+10": [10, 115, 6], "2g^2+21g+2": [2, 21, 2],
      "88g^2-74g-13": [-13, -74, 88], "6g^2+5g+2": [2, 5, 6], "2g^2+5g+4": [4, 5, 2],
      "46g^2-279g-28": [-28, -279, 46], "38g^2-1593g-146": [-146, -1593, 38],
      "938g^3+358g^2+257g+27": [27, 257, 358, 938]}
primes = [int(x) for x in sys.argv[1].split(",")]
want = int(sys.argv[2])
only = sys.argv[3].split(";") if len(sys.argv) > 3 else list(QS)
for name in only:
    co = QS[name]
    done = 0
    for p in primes:
        if done >= want:
            break
        q = nmod_poly([c % p for c in co], p)
        roots = [int(-r.coeffs()[0] * pow(int(r.coeffs()[1]), -1, p)) % p for r, e in q.factor()[1] if r.degree() == 1]
        sq = [(g0, next((x for x in range(1, p) if x * x % p == g0), None)) for g0 in roots if pow(g0, (p - 1) // 2, p) == 1]
        if not sq:
            continue
        g0, T0 = sq[0]
        out = subprocess.run(["swarm/sw", "run", "M328", "swarm/M328/review/code/wchk.py", "5", f"t:{T0}", "+", "sym",
                              str(p), "full"], capture_output=True, text=True, env=dict(os.environ, ELIM="1"))
        v = [l for l in out.stdout.splitlines() if l.startswith("VERDICT")]
        m = [l for l in out.stdout.splitlines() if "msolve" in l]
        print(f"{name}: p={p} g0={g0} T0={T0}: {v[0] if v else 'NO VERDICT ' + out.stderr[-200:]}  [{m[0][-60:] if m else ''}]", flush=True)
        done += 1
