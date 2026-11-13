"""Perfectly harmonic functions in R^3 (see ph_frame.py): the e3-chain.
After stage A of ph_frame.py every e3-derivative of the invariants y = (k, b1, b2, p, q, r) is an explicit
rational function of y (denominator 16 k), so along each field line y obeys an autonomous ODE y' = X3(y), and the
algebraic condition C3(y) = 0 must hold together with all its iterated derivatives X3^j(C3) = 0.
This script computes the chain and Groebner bases of the ideals (saturated at k != 0).

Run: swarm/sw run C7 swarm/C7/ph_chain.py
"""
import pickle
import sympy as sp

k, b1, b2, p, q, r = sp.symbols("k b1 b2 p q r")
Y = (k, b1, b2, p, q, r)
r1 = -(-3*b1**2*b2 + 4*b1**2*p - 8*b1*b2*q - 24*b1*k*r + 3*b2**3 - 4*b2**2*p + 20*b2*k**2 - 32*k**2*p)/(16*k)
r2 = -(3*b1**3 + 4*b1**2*q - 3*b1*b2**2 + 8*b1*b2*p + 20*b1*k**2 - 4*b2**2*q - 24*b2*k*r + 32*k**2*q)/(16*k)
r3 = -(b1**2*r + 2*b1*k*p - b2**2*r + 2*b2*k*q)/(2*k)
X3 = {k: (b1**2 - b2**2) / 4, b1: r * b2 - k * b1, b2: k * b2 - r * b1,
      p: r1 - p * k + q * r - r * b1 + k * b2, q: r2 - p * r + q * k - r * b2 + k * b1, r: r3}
C3 = -b1**2*k + 2*b1*b2*r - 4*b1*k*q - b2**2*k + 4*b2*k*p + 4*k**3 - 8*k*r**2


def d3(f):
    return sp.expand(sp.numer(sp.together(sum(sp.diff(f, y) * X3[y] for y in Y))))


def strip_k(f):
    """remove powers of k (we work where k != 0) and numeric content."""
    f = sp.Poly(f, *Y)
    while True:
        qq, rr = sp.div(f, sp.Poly(k, *Y))
        if rr.is_zero and not f.is_zero:
            f = qq
        else:
            break
    return f.primitive()[1].as_expr()


if __name__ == "__main__":
    chain = [strip_k(C3)]
    for j in range(4):
        chain.append(strip_k(d3(chain[-1])))
        print(f"C{j + 4}: degree {sp.Poly(chain[-1], *Y).total_degree()}, terms {len(sp.Poly(chain[-1], *Y).terms())}",
              flush=True)
    pickle.dump([str(c) for c in chain], open("swarm/C7/ph_chain.pkl", "wb"))
    # value of the chain on the helicoid family: b1 = sigma*b2 (should vanish for suitable p, q, r) -- checked in
    # ph_helicoid.py.  Here: does the chain force b1^2 = b2^2 ?
    for n in (2, 3, 4):
        G = sp.groebner(chain[:n], *Y, order="grevlex")
        print(f"ideal of first {n} conditions: {len(G.exprs)} basis elements, degrees",
              sorted(sp.Poly(g, *Y).total_degree() for g in G.exprs), flush=True)
        test = k**4 * (b1**2 - b2**2) ** 3
        print("   k^4 (b1^2-b2^2)^3 in ideal:", G.contains(test), flush=True)
