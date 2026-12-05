"""Exact Hilbert-series check from the leading monomials of a Singular basis."""
from collections import Counter
from functools import cache
from itertools import accumulate

from qslib import singular


EXPONENTS = """
proc x88exponents(ideal basis) {
    string answer="";
    for (int j=1; j<=size(basis); j++) {
        if (j>1) { answer=answer+"|"; }
        answer=answer+string(leadexp(basis[j]));
    }
    return(answer);
}
"""


def hilbert_commands(basis, prefix=""):
    return [singular.emit(prefix+"dimension", f"dim({basis})"),
            singular.emit(prefix+"hilbert", f"hilb({basis},2)"),
            singular.emit(prefix+"exponents", f"x88exponents({basis})")]


def minimal(generators):
    keep = []
    for mon in sorted(set(generators), key=lambda m: (sum(m), m)):
        if not any(all(i <= j for i,j in zip(divisor,mon)) for divisor in keep):
            keep.append(mon)
    return tuple(keep)


@cache
def numerator(mons):
    """Numerator of the standard-monomial series with denominator (1-s)^d."""
    if not mons:
        return (1,)
    if not any(mons[0]):
        return (0,)
    out = Counter()
    cuts = sorted({0, *(mon[-1] for mon in mons)})
    for i, start in enumerate(cuts):
        # In this interval of last-variable exponents, exactly these projected
        # generators forbid monomials in the first d-1 variables.
        projected = minimal(mon[:-1] for mon in mons if mon[-1] <= start)
        for j, coefficient in enumerate(numerator(projected)):
            out[start+j] += coefficient
            if i+1 < len(cuts):
                out[cuts[i+1]+j] -= coefficient
    return tuple(out[i] for i in range(max(out)+1))


def polynomial_from_basis(values, variables, prefix=""):
    heads = [tuple(map(int,word.split(","))) for word in values[prefix+"exponents"].split("|")]
    assert all(len(head) == variables for head in heads)
    coeffs = list(numerator(minimal(heads)))
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    dim = variables
    while coeffs and sum(coeffs) == 0:
        coeffs = list(accumulate(coeffs))[:-1]  # divide by 1-s
        dim -= 1
    singular_coeffs = list(map(int,values[prefix+"hilbert"].split(",")))
    while singular_coeffs and not singular_coeffs[-1]:
        singular_coeffs.pop()
    assert coeffs == singular_coeffs and dim == int(values[prefix+"dimension"]) == 2
    print(prefix+"standard monomials:", len(minimal(heads)), "minimal generators; numerator", coeffs)
    return sum(coeffs), sum((1-j)*v for j,v in enumerate(coeffs))


def checked_run(script, timeout):
    result = singular.run(script, timeout=timeout, max_rss_gb=2.4)
    print(result.summary(), flush=True)
    if not result.ok:
        print(result.error_lines, result.fatal_lines, flush=True)
        raise SystemExit(3)
    print(result.values, flush=True)
    return result.values
