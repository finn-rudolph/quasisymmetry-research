# Exact independent exclusion of the D2,y=1 slice

**PASS, exact characteristic-zero certificate.** The independent checker
`audit_exception2_y1.py` passed in0.008 seconds and saved
`runs/audit_exception2_y1.json` with `verified: true`. Its log is
`runs/audit_exception2_y1.txt`. An initial output-serialization failure on a
FLINT integer was fixed by explicit integer conversion; the complete check
was rerun successfully.

The precise statement is that the source system
`runs/scope_exception2_system.ms`, restricted to y=1, has no common zero
over any extension of Q with x!=0. It is the D2 divisor `w=2*y-2`, so this
slice has w=0. This is not a proof for arbitrary y on D2.

## Independently checked algebra

The checker parses every literal source equation and checks the original
saturation `sat*x*y-1`. It independently specializes y=1 coefficientwise.
It imports neither the producer nor any of its algebra helpers. Starting
with the first two specialized equations F,H, it verifies

    F = L(x)*p+N(x).

The coefficient arrays in `runs/cert_exception2_y1.json.gz` give primitive
integer representatives for L,N of degrees2,3. The checker compares them
to the actual coefficients up to nonzero rational scalars, verifies degree
preservation modulo32003, and checks the supplied Bezout identity equal to1.

It substitutes `p=-N/L` into H by multiplying by the actual needed power of
L, strips only checked factors x,L and a nonzero rational scalar, and
verifies the resulting polynomial is exactly proportional to

    a(x)*K+c(x).

The stored primitive representatives for a,c have degrees7,8. Their
degree-preserving modular Bezout identity is independently checked too.

The checker then makes both rational substitutions in all six remaining
source equations. Each denominator power is retained explicitly, and every
removed factor is restored and checked. The normalized rows have the form

    A_i(x)*K2+B_i(x)*T+C_i(x),  i=0,...,5.

The check includes all eighteen actual row coefficients. It recomputes the
augmented determinants for rows012 and013 using six signed products,
restores every stripped factor, and compares their primitive integer
representatives to the certificate. These have degrees14,15, preserved
modulo32003, where the third supplied Bezout identity equals1. The checker
saves the row substitutions, factor exponents, and all comparison scalars.

## Proof, including the apparent denominator exceptions

For integer univariate polynomials whose degrees survive modulo a prime,
a modular Bezout identity1 implies coprimality over Q. Indeed a primitive
positive-degree common Q factor divides both integer polynomials by Gauss's
lemma. Their surviving leading coefficients force that factor's degree to
survive as well, contradicting the modular identity. Thus all three
independently verified modular identities certify Q-coprimality.

At a source solution, F=0. If L=0 then N=0, which the first coprimality
certificate forbids. Hence L is necessarily nonzero, and the rational
pressure substitution is valid for every possible solution; no L=0 branch
has been silently removed.

With x,L nonzero, the normalized second equation is equivalent to H=0.
If a=0 then c=0, which the second certificate forbids. Thus a is necessarily
nonzero too, and `K=-c/a` loses no solution. All six subsequent row divisions
are therefore by established nonzero quantities x,L,a and constants.

Consistency of the six geometry equations forces the two checked
three-by-three augmented minors to vanish, even where the geometry columns
lose rank. Their normalized degree14/15 representatives are coprime over Q
by the third certificate, so they have no common complex x root. This
contradiction excludes every possible source solution on the stated slice.
The weak Nullstellensatz identifies the specialized saturated ideal with
the unit ideal over Q. QED.

This is a finite formal coefficient obstruction with the inherited
circular-base, stellarator-symmetry, nonzero-transform and particular-beta
assumptions. It does not establish an exclusion of the full D2 chart or
general quasisymmetric equilibria.

Reproduce with:

    SW_TIMEOUT=10 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/audit_exception2_y1.py > swarm/X30/runs/audit_exception2_y1.txt 2>&1
