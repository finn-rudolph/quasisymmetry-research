# Last updated 2026-11-27 15:37 by the referee of X54 (Claude Opus 5.5)
"""Referee of X54: specialisation bounds the generic degree of a square system only from below.

f = (Q x - 1)(x^2 - a), Q = 65521 * 65519, one unknown x, one parameter a.  Over Q(a) the fibre has length 3 (the
sheet x = 1/Q is not integral at either prime).  Over F_p(a) and at F_p-points a0, e.g. the non-square a0 = 29, for both
primes, the fibre is reduced of length 2 (x^2 - a0), and Frobenius acts on those two sheets as a 2-cycle.  So a
reduced residue fibre of full observed length at every tested point of two primes is compatible with a larger
generic degree: the Frobenius elements then act on 2 of the 3 generic sheets.  This is the shape of the premise that
13abce5a needs (generic degree <= 536) and that no slice or modular computation can supply.
Usage: swarm/sw run X54 swarm/X54/review/ref_degree_toy.py"""
from qslib import singular

Q = 65521 * 65519
ROW = "(%d*x-1)*(x^2-a)" % Q


def check(char, params, rows, items):
    script = ['LIB "primdec.lib";', singular.ring(char, ["x"], params=params)]
    script.append("ideal I = %s;" % rows)
    script.extend(singular.emit(k, e) for k, e, _ in items)
    r = singular.run("\n".join(script), timeout=60)
    if not r.ok:
        raise SystemExit(r.summary())
    for k, _, want in items:
        got = r.values.get(k)
        print("%s: %s" % (k, got))
        if got != want:
            print("UNEXPECTED (wanted %s)" % want)
            raise SystemExit(3)


def main():
    check(0, ["a"], ROW, [("generic_length_over_Q_a", "vdim(std(I))", "3")])
    for p in (65521, 65519):
        check(p, ["a"], ROW, [("generic_length_over_F%d_a" % p, "vdim(std(I))", "2")])
        # a0 = 29: a non-square modulo both primes (Euler's criterion, printed): a reduced fibre, Frobenius a 2-cycle
        check(p, [], ROW.replace("a", "29"), [
            ("fibre_length_at_a29_mod_%d" % p, "vdim(std(I))", "2"),
            ("fibre_radical_length_at_a29_mod_%d" % p, "vdim(std(radical(I)))", "2"),
        ])
        print("29 is a square mod %d: %s (no: Frobenius swaps the two residue sheets)" % (p, pow(29, (p - 1) // 2, p) == 1))


if __name__ == "__main__":
    main()
