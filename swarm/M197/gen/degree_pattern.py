"""M197: D-degree bounds of the closed-system input (C_0, M) of X155 (16) over all flux and meridional orders
kept by check_det.py (XCAP 8, theta cap 20), propagated through C_{i+1} = d_theta C_i + C_i M by max-plus,
and the tropical determinant of the resulting bound pattern. If it is 21, the degree bound of X155 §2 follows
from degree propagation alone for every input with these entry bounds (a CLAIM about the bounds themselves,
which come from (12)-(15) and are checked here only on X155's jets). Usage:
    swarm/sw run <ID> swarm/M197/gen/degree_pattern.py "('ordinary',0,3,2,-1)" [...more cases]
"""
import sys, itertools, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("ae", ROOT / "lean-pressure/gen/angular_eight.py")
ae = importlib.util.module_from_spec(spec); spec.loader.exec_module(ae)
cd = ae.load_x155()
NEG = -10**6

def degs(form, xmax=None):
    out = []
    for j in range(1, 9):
        d = NEG
        for (i, p, l), ser in form.v.items():
            if l == j and (xmax is None or i <= xmax) and any(ser[k] for k in range(min(ser.prec, 21))):
                d = max(d, p)
        out.append(d)
    return out

def tropical(P):
    return max(sum(P[i][p[i]] for i in range(8)) for p in itertools.permutations(range(8)))

for arg in sys.argv[1:] or ["('ordinary',0,3,2,-1)"]:
    case = tuple(eval(arg))
    jets = cd.geometry(*case)
    C0, Ms = ae.closed_system(cd, *jets)
    for xmax in (0, None):
        c0 = degs(C0, xmax)
        m = [degs(Ml, xmax) for Ml in Ms]
        pat = [c0]
        for i in range(7):
            prev = pat[-1]
            pat.append([max(prev[j], max(prev[l] + m[l][j] for l in range(8))) for j in range(8)])
        pat = [[max(d, NEG) for d in r] for r in pat]
        label = "flux order 0 only" if xmax == 0 else "all flux orders"
        print(case, label)
        print("  deg M (rows: d/dtheta of y d u e s w h r):", [[d if d > NEG // 2 else '-' for d in r] for r in m])
        print("  deg C_0:", [d if d > NEG // 2 else '-' for d in c0])
        print("  propagated bounds:", [[d if d > NEG // 2 else '-' for d in r] for r in pat])
        print("  tropical bound:", tropical(pat))
