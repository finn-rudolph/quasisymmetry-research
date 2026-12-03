"""Cross-check the designed finite shear with the Cartesian one-system.

No matrix rows or truncated-field coordinates from the design are imported:
only its radial Cauchy series and two normalized-flux profiles are used.
"""

import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

from design import design

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"brief"))
from axis_seed import axis_rank


def multiply(f, g, n):
    ans = [Q(0)]*(n+1)
    for i, v in enumerate(f[:n+1]):
        if v:
            for j, w in enumerate(g[:n-i+1]):
                ans[i+j] += v*w
    return ans


def composition(f, inner, n):
    assert inner[0] == 0
    ans = [Q(0)]*(n+1)
    for v in reversed(f[:n+1]):
        ans = multiply(ans, inner, n)
        ans[0] += v
    return ans


def inverse(f, n):
    ans = [Q(0)]*(n+1)
    ans[1] = 1/f[1]
    for i in range(2, n+1):
        ans[i] = -composition(f, ans, i)[i]/f[1]
    assert composition(f, ans, n) == [Q(0), Q(1)]+[Q(0)]*(n-1)
    return ans


def ordinary_data(radial, S, V, n):
    # J=Phi', J(0)=1, J'=(S-V)J.  P(Phi(W))'=J²V.
    U = [s-v for s, v in zip(S, V)]
    J = [Q(1)]
    for i in range(n):
        J.append(sum(U[j]*J[i-j] for j in range(min(i+1, len(U))))/(i+1))
    phi = [Q(0)]+[J[k-1]/k for k in range(1, n+1)]
    back = inverse(phi, n)
    Ip = composition(J, back, n)
    dp = multiply(multiply(J, J, n), V, n)
    Pp = composition([Q(0)]+[dp[k-1]/k for k in range(1, n+1)], back, n)
    x = [Q(0), Q(1, 2)]
    for j in range(2, n+1):
        x.append(x[-1]*(Q(3, 2)-j)/j)
    f = composition(phi, composition(radial, x, n), n)
    return dict(R0=1, F=f, G=[], I=Ip, P=Pp)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--a", default="1")
    p.add_argument("--d", default="2")
    p.add_argument("--stages", nargs="+", type=int, default=[9, 10, 11])
    p.add_argument("--primes", nargs="+", type=int, default=[40009, 40031])
    args = p.parse_args()
    W, _, _, _, S, V, _ = design(8, Q(args.a), Q(args.d))
    data = ordinary_data([W.get((i, 0), Q(0)) for i in range(9)], S, V, max(args.stages)+4)
    for p in args.primes:
        for L in args.stages:
            result = axis_rank(L, p, **data)
            assert result["residual_max"] == 0 and (L != 9 or result["nullity"] >= 59)
            print(json.dumps(result), flush=True)
    print("PASS")


if __name__ == "__main__":
    main()
