"""Characteristic-zero state limit, followed by the projective Hilbert polynomial.

The Laurent polynomials for the reduced vector field and for the undifferentiated
rows come from raw.py. Integrate in the seven invariant coordinates; reconstruct
the normalized quadrupole jets by (D+u) and (D+v). Scope is derivative orders 0..2.
"""
import argparse
from functools import cache
from math import factorial

from flint import fmpq_mpoly_ctx
from qslib import singular

from raw import INV, OUTPUT, STATE, face, principal_field, row, scores


def products(terms):
    result = []
    for mon, co in terms:
        keys = []
        for k, e in mon:
            keys.extend([INV[k] if e < 0 else k] * abs(e))
        result.append((tuple(keys), co))
    return result


class Series:
    def __init__(self, coefficients, one):
        self.coeffs = coefficients
        self.one = one
        self.zero = one * 0

    @cache
    def product(self, keys, degree):
        if not keys:
            return self.one if degree == 0 else self.zero
        if len(keys) == 1:
            return self.coeffs[keys[0]][degree]
        return sum((self.coeffs[keys[0]][j] * self.product(keys[1:], degree-j)
                    for j in range(degree+1)), self.zero)

    def evaluate(self, prepared, degree):
        return sum((co * self.product(keys, degree) for keys, co in prepared), self.zero)


def limit_generators():
    ring = fmpq_mpoly_ctx.get(("a", "u", "v", "w"))
    a, u, v, w = ring.gens()
    one = ring.constant(1)
    # w is an initial-condition variable. Integrate eta, including at w=0.
    positions = dict(t=1, c=3, d=5)
    vals = {k: value*one for k, value in positions.items()}
    vals.update(a=a, u=u, v=v, eta=2*w*w)
    data = {k: [v0] for k, v0 in vals.items()}
    field = {k: products(f) for k, f in principal_field("state").items()}
    outputs = {name: face(row(name)[1], "state") for name in OUTPUT}
    largest_jet = max(int(k[1:]) for f in outputs.values() for mon, _ in f
                      for k, _ in mon if k[:1] in ("r", "s") and k[1:].isdigit())
    through = 2 + largest_jet - 1   # r_j=(D+u)^(j-1) u; its second derivative is needed
    data["delta"] = [one] + [0*one]*through
    for k, inv in INV.items():
        data[inv] = [one / positions[k]]
    series = Series(data, one)
    for n in range(through+1):
        if n:
            for k, inv in INV.items():
                back = sum((data[k][j]*data[inv][n-j] for j in range(1, n+1)), 0*one)
                data[inv].append(-data[inv][0]*back)
        if n < through:
            rhs = {k: series.evaluate(field[k], n)/(n+1) for k in STATE}
            for k, value in rhs.items():
                data[k].append(value)
    for head, vel in (("r","u"), ("s","v")):
        prev = data[vel]
        for j in range(2, largest_jet+1):
            nxt = [(n+1)*prev[n+1] + sum((data[vel][l]*prev[n-l] for l in range(n+1)), 0*one)
                   for n in range(len(prev)-1)]
            data[head+str(j)] = prev = nxt
        assert len(prev) == 3
    out = []
    homogeneous = fmpq_mpoly_ctx.get(("a", "u", "v", "w", "h"))
    for name, top in outputs.items():
        charge, full = row(name)
        prepared = products(top)
        nominal = max(scores(full, "velocity"))
        total = max(scores(full, "state"))
        # Xi-hFFF = 6 H03 in the K=1 section. Raw level-5 rows are charged:
        # physical output = K^charge * normalized output. K'/K=a-2c.
        scalar = 6 if name == "L4_H03" else 1
        if name == "L4_H03":
            charge = 0
        log0 = charge*(a-2*data["c"][0])
        log1 = charge*(data["a"][1]-2*data["c"][1])
        scale = [one, log0, (log1+log0**2)/2]
        evaluated = [series.evaluate(prepared, j) for j in range(3)]
        lengths = []
        for j in range(3):
            p = scalar * factorial(j) * sum((scale[l]*evaluated[j-l] for l in range(j+1)), 0*one)
            terms = {}
            for ex, co in p.terms():
                hpower = nominal+j-sum(ex)
                assert hpower >= 0
                terms[(*ex, hpower)] = co
            out.append(homogeneous.from_dict(terms))
            lengths.append(len(terms))
        print(name, "state/velocity degrees", total, nominal, "terms at orders 0,1,2", *lengths, flush=True)
    return homogeneous, out


def polynomial_from_series(values, dimension_key, series_key):
    assert int(values[dimension_key]) == 2
    numerator = [int(x) for x in values[series_key].split(",")]
    return sum(numerator), sum((1-j)*v for j, v in enumerate(numerator))


def checked_run(script, timeout):
    result = singular.run(script, timeout=timeout, max_rss_gb=2.4)
    print(result.summary(), flush=True)
    if not result.ok:
        print(result.error_lines, result.fatal_lines, flush=True)
        raise SystemExit(3)
    print(result.values, flush=True)
    return result.values


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=0)
    parser.add_argument("--timeout", type=int, default=420)
    args = parser.parse_args()
    ring, polynomials = limit_generators()
    names = ring.names()
    src = [singular.ring(args.prime, names), singular.ideal(polynomials, names),
           "ideal B=std(I); ideal J=I,h; ideal C=std(J);",
           singular.emit("dimension", "dim(B)"), singular.emit("hilbert", "hilb(B,2)"),
           singular.emit("boundary_dimension", "dim(C)"), singular.emit("boundary_hilbert", "hilb(C,2)")]
    values = checked_run("\n".join(src), args.timeout)
    full = polynomial_from_series(values, "dimension", "hilbert")
    boundary = polynomial_from_series(values, "boundary_dimension", "boundary_hilbert")
    print("characteristic", args.prime, "Hilbert polynomials (slope, constant)", full, boundary)
    assert full == (4,72) and boundary == (4,30)


if __name__ == "__main__":
    main()
