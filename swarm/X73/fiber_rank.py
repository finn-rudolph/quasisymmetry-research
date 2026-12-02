"""Differentials of the inferred level-5 constants and their Lie derivatives.

SW_MEM_GB=2 swarm/sw run X73 swarm/X73/fiber_rank.py
The optional --full flag uses every input term. By default take the highest
weight part, which is independent of all seven lower profile constants.
"""
import argparse
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "brief"))
import rank_test as rt


def principal_part(data, residuals):
    weights = dict.fromkeys(rt.CONSTS4, 0)
    weights.update(I=0, K0=-1, Kb0=-1, g0=1, gb0=1, u0=1, ub0=1,
                   q0=-2, qb0=-2, J=8, hFFF=16, hFFFF=22,
                   mFFF=18, mFFG=16, mFGG=14, mGGG=12)
    for j in range(7):
        weights[f"Q{j}"] = weights[f"Qb{j}"] = 2+2*j
    degrees = dict(Q2=6, Qb2=6, ImQQ3=10, Xi=16)
    degrees.update({k: 15 if "_W" in k else 18 for k in residuals if k.startswith("L5")})
    amplitude = dict.fromkeys(weights, 0)
    amplitude.update(K0=1, Kb0=1, g0=1, gb0=1, u0=-1, ub0=-1, hFFF=-4)
    amplitude.update({v: -6 for v in rt.NEW})
    output_amplitude = dict(Q2=0, Qb2=0, ImQQ3=0, Xi=-4)
    output_amplitude.update({k: -1 if "_W" in k else -2 for k in residuals if k.startswith("L5")})
    def select(table):
        result = {}
        for key, terms in table.items():
            if key not in degrees:
                continue
            values = [sum(weights[v]*e for v, e in monomial) for _, _, monomial in terms]
            assert max(values) == degrees[key], key
            result[key] = [term for degree, term in zip(values, terms) if degree == degrees[key]]
            assert all(v not in rt.CONSTS4 for _, _, monomial in result[key] for v, _ in monomial)
            assert all(sum(amplitude[v]*e for v,e in monomial) == output_amplitude[key]
                       for _, _, monomial in result[key])
        return result
    return select(data), select(residuals)


def jets_of_outputs(x, consts, order):
    """Ordinary series in s with first variations in all nine state variables."""
    t = order + 1
    curve = rt.orbit(x, consts, t+6)
    coordinates = {name: rt.trunc(curve[name], t) for name in rt.STATE}
    for inv, var in (("u0","K0"), ("ub0","Kb0"), ("q0","Q0"), ("qb0","Qb0")):
        coordinates[inv] = rt.sinv(coordinates[var], t)
    xi = rt.peval(rt.parse(rt.DATA["Xi"], consts), coordinates, t, {})
    w = -2*rt.IU * ((rt.smul(coordinates["Kb0"], coordinates["g0"], t)
                       - rt.smul(coordinates["K0"], coordinates["gb0"], t)) % rt.p) % rt.p
    assert not np.any(w[1:])
    env = dict(coordinates, hFFF=xi)
    for base in ("Q","Qb"):
        for j in range(7):
            env[f"{base}{j}"] = rt.deriv_series(curve[f"{base}0"], j, t)
    cache = {}
    rows = {}
    for key in ("L5_W12", "L5_W21", "L5_H22"):
        parts = rt.split_linear(rt.parse(rt.RES[key], consts), rt.NEW)
        rows[key] = {u: rt.peval(poly, env, t, cache) for u, poly in parts.items()}

    # R(s,m), partial_s R(s,m) have m held fixed inside each row.
    # Solve this moving matrix system as a series, including its first variation.
    A, b = [], []
    for j in (0, 1):
        for key in ("L5_W12", "L5_W21"):
            row = rows[key]
            assert not np.any(row["hFFFF"])
            A.append([rt.deriv_series(row[u], j, order) for u in rt.NEW_W])
            b.append(-rt.deriv_series(row[None], j, order) % rt.p)
    A0 = [[int(a[0, 0]) for a in row] for row in A]
    coeffs = [np.zeros((order+1, rt.DIM), dtype=np.int64) for _ in rt.NEW_W]
    assert rt.rank_mod(A0) == 4
    for n in range(order+1):
        rhs = [r[n].copy() for r in b]
        for i, row in enumerate(A):
            for col, a in enumerate(row):
                for j in range(1,n+1):
                    rhs[i] = (rhs[i]-rt.rmul(a[j],coeffs[col][n-j])) % rt.p
        m0 = rt.solve_mod(A0,[int(r[0]) for r in rhs])
        for col, v in enumerate(m0):
            coeffs[col][n,0] = v
        for i,row in enumerate(A):
            for col,a in enumerate(row):
                rhs[i][1:] = (rhs[i][1:] - a[0,1:]*m0[col]) % rt.p
        for j in range(1,rt.DIM):
            dm = rt.solve_mod(A0,[int(r[j]) for r in rhs])
            for col,d in enumerate(dm):
                coeffs[col][n,j] = d
    H = rows["L5_H22"]
    value = rt.trunc(H[None],order)
    for u, m in zip(rt.NEW_W,coeffs):
        value = (value + rt.smul(rt.trunc(H[u],order),m,order)) % rt.p
    h4 = -rt.smul(value, rt.sinv(rt.trunc(H["hFFFF"],order),order), order) % rt.p
    return {"W": w, "Xi": xi, **dict(zip(rt.NEW_W,coeffs)), "h4": h4}


def signed_det(rows):
    a = [[int(x) for x in row] for row in rows]
    value = 1
    for i in range(len(a)):
        j = next((j for j in range(i,len(a)) if a[j][i] % rt.p), None)
        if j is None:
            return 0
        if i != j:
            a[i],a[j] = a[j],a[i]
            value = -value
        pivot = a[i][i] % rt.p
        value = value * pivot % rt.p
        for j in range(i+1,len(a)):
            coeff = a[j][i]*pow(pivot,-1,rt.p) % rt.p
            a[j] = [(v-coeff*w) % rt.p for v,w in zip(a[j],a[i])]
    return value


def run(args):
    rt.set_prime(args.prime)
    if args.point == "pstar":
        prime,x,consts = rt.pstar()
        assert args.full and args.order >= 1
    else:
        prime = rt.p
        # Real Bishop data for the characteristic-zero lift. Both new-constant
        # and frame-quotient guards can be checked directly on these values.
        i = rt.IU
        if args.point == "symmetric":
            x = [1,1,2*i,-2*i,3*i,-3*i,5,5,0]
        else:
            x = [1,1,1+2*i,1-2*i,2+3*i,2-3*i,4+5*i,4-5*i,6]
        x = [v % prime for v in x]
        consts = dict.fromkeys(rt.CONSTS4,0)
        consts["hF"] = -1
    if not args.full:
        rt.DATA, rt.RES = principal_part(rt.DATA,rt.RES)
        # hF*K in g' has weight -1, below 3.
        consts = dict.fromkeys(rt.CONSTS4,0)
    outputs = jets_of_outputs(x,consts,args.order)
    print("model", "full" if args.full else "principal", "point",args.point,
          "p",rt.p,"i",rt.IU,"W",int(outputs["W"][0,0]))
    print("residue state", x)
    rotation = np.array([rt.IU*weight*v % rt.p
                         for weight,v in zip((1,-1,1,-1,2,-2,2,-2,0),x)], dtype=np.int64)
    full_rows, selected, labels = [], [], []
    for j in range(args.order+1):
        for name, ser in outputs.items():
            if name=="W" and j:
                continue
            d = ser[j,1:]*math.factorial(j) % rt.p
            assert sum(int(a)*int(b) for a,b in zip(d,rotation)) % rt.p == 0
            # Fix K; the other columns form a section of the phase action.
            row = d[1:].tolist()
            full_rows.append(row)
            if rt.rank_mod(selected+[row]) > len(selected):
                selected.append(row)
                labels.append((name,j))
        print("up to derivative",j,"rank",rt.rank_mod(full_rows))
    print("selected rows",labels)
    print("columns",rt.STATE[1:])
    for row in selected:
        print(row)
    if len(selected)==8:
        print("det",signed_det(selected))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--point", choices=("regular","symmetric","pstar"),default="regular")
    parser.add_argument("--order",type=int,default=1)
    parser.add_argument("--prime",type=int,default=67108837)
    run(parser.parse_args())
