# Last updated 2026-11-27 15:08 by X54
"""Check small examples used in the inference audit."""
from qslib import singular


def check(ring, expressions):
    script = [ring]
    script.extend(singular.emit(label, expression) for label, expression, _ in expressions)
    result = singular.run("\n".join(script), timeout=20)
    if not result.ok:
        raise SystemExit(result.summary())
    for label, _, expected in expressions:
        observed = result.values.get(label)
        if observed != expected:
            raise SystemExit(f"{label}: expected {expected}, got {observed}")
        print(f"{label}: {observed}")


def main():
    for prime in (65521, 65519, 0):
        check(singular.ring(prime, ["x"]), [
            (f"two_prime_example_vdim_{prime}", "vdim(std(ideal(4292870399*x-1)))", "0" if prime else "1"),
        ])
    check(singular.ring(5, ["x"]), [
        ("unweighted_length", "vdim(std(ideal(x-1)))", "1"),
        ("inseparable_pullback_length", "vdim(std(ideal(x^5-1)))", "5"),
        ("inseparable_pullback_equals_fat_point", "size(reduce(std(ideal(x^5-1)),std(ideal((x-1)^5))))", "0"),
        ("proper_residue_system_length", "vdim(std(ideal(x^2-2)))", "2"),
        ("no_F5_point", "vdim(std(ideal(x^2-2,x^5-x)))", "0"),
    ])
    for prime in (0, 5):
        rows = "ideal(x*(5*x-1),5*(5*x-1))"
        check(singular.ring(prime, ["x"]), [
            (f"same_length_{prime}", f"vdim(std({rows}))", "1"),
            (f"same_length_different_point_{prime}", f"string(std({rows})[1])", "x" if prime else "5*x-1"),
        ])


if __name__ == "__main__":
    main()
