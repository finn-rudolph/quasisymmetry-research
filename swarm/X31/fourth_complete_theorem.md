# Complete fourth-order classification on the frequency-separated divisor

Evidence: exact characteristic-zero Groebner dimension, independently verified
rational univariate representation, exact Sturm counts, and exact rational
interval signs. The separate nonclosure conclusion uses the certified Arb
calculation in `pressure_fourth_candidate_cert.py`.

## Statement

**Theorem C.** Consider the frequency-separated third-order MHS family in
`pressure_new_family.md`, with `A>1`, `omega>0`, real `J`,
`nu!=0,omega`, and the specified phi-independent particular beta branch.
There is exactly one triple `(A,J,omega)` that permits fourth-order completion.
It has `nu=2omega`. In the variables `r=J/omega`, `x=omega^2`, its approximate
coordinates are

    A = 1.104777566871611800549424190945172234600647751867116196...,
    r = 0.464008904825149849968947833628605334810120740687841826...,
    x = 0.022612802324297926473958584676615153060276519526010162... .

The decimals are for identification only. The exact point is the unique root
of the three integer polynomials in `runs/pressure_double_reduced.json` with
`A>1,x>0`; a rational univariate representation and an isolating interval are
given below. Its axis is not closed. Thus **no closed member of this family
passes fourth physical order on the specified beta branch**.

Axis phase, Euclidean position, and frame choices are inessential geometric
gauges, not extra triples in the classification. The theorem concerns finite
formal expansions and does not construct a convergent equilibrium. It excludes
neither other axis families nor resonant homogeneous beta branches.

## Proof

### Reduction to three polynomials

Section 4 of `pressure_new_family.md` proves that fourth order forces
`nu=2omega`. Section 5 eliminates the six new fourth-order profile coefficients,
with nonzero pivot determinant `-1327104 A omega^3/625`, leaving exactly three
polynomial equations. After substituting `J=r omega`, dividing nonzero powers
of `omega`, and setting `x=omega^2`, their primitive integer forms are the three
explicit entries of `runs/pressure_double_reduced.json`. Denote them by
`f1(A,r,x), f2(A,r,x), f3(A,r,x)`.

The physical domain is precisely `A>1,x>0`; then `omega=sqrt(x)>0` and
`J=r sqrt(x)` recover a unique original triple. Adjoin one variable `z` and
the equation

    z x A (A^2-1) - 1 = 0.

Every physical solution extends uniquely to a solution of the ideal

    I=(f1,f2,f3,z x A (A^2-1)-1) in Q[z,A,r,x].

The saturation excludes only parameter values outside the stated physical
domain. The input is explicit in `fourth_complete_dimension.sing` and is
regenerated from the polynomial dictionary by `fourth_complete_prepare.py`.

### Exact characteristic-zero dimension

The script `fourth_complete_dimension.sing` computes a standard basis over
the rational field, in graded reverse lexicographic order. It has 35 elements,
and the number of standard monomials is 58:

    dim_Q Q[z,A,r,x]/I = 58.

The recorded exact output is `runs/fourth_complete_dimension.txt`. This
computation is in characteristic zero, not a dimension inference from reduction
modulo a prime. In particular the zero set over the algebraic closure of Q has
at most 58 distinct points, since each distinct point contributes at least one
to the dimension of a zero-dimensional quotient.

### Independently verified univariate representation

The file `runs/pressure_double_p0_param.txt` provides candidate integer
polynomials `P(t),N_z(t),N_A(t),N_r(t)` and positive integer denominators

    d_z=1744410279638869760750080,  d_A=6,  d_r=1.

They are used only as proposed algebraic data, not as a trusted solver verdict.
`fourth_complete_rur.py` parses those exact coefficients and checks, using
independent FLINT rational-polynomial arithmetic, that

    degree(P)=58,          gcd(P,P')=1,
    x=t,
    z=-N_z(t)/(d_z P'(t)),
    A=-N_A(t)/(6 P'(t)),
    r=-N_r(t)/P'(t)

annihilates each of the four generators of `I` in `Q[t]/(P)`.
The script computes the inverse of `P'` by the exact extended Euclidean
algorithm, substitutes the rational coordinate polynomials, and checks all
four remainders are exactly zero.

Because `P` is squarefree, it has 58 distinct roots over the algebraic closure.
The denominator `P'` is nonzero at each root. The 58 images are distinct,
because their `x` coordinates are the distinct roots themselves. They are
therefore 58 distinct points of the zero set of `I`. The preceding upper bound
of 58 proves that the representation is exhaustive: no other complex or real
solution is omitted. It also proves that the ideal is radical, though that
additional fact is not needed here.

### Exact real-root and physical-domain count

The same verifier constructs the exact Sturm sequence of `P` over Q. The
variation difference between negative and positive infinity is exactly 10,
so `P` has exactly 10 real roots. Its remaining 48 roots are nonreal; they
cannot represent real parameter triples since `x=t`.

The ten rational intervals proposed in `runs/pressure_double_p0_solution.txt`
are checked independently. They are pairwise disjoint, and the exact Sturm
variation difference at the endpoints of each is one. These ten counts agree
with the total count, proving that the intervals cover all real roots.

For each interval the verifier then evaluates, with rational interval Horner
arithmetic, both `P'` and

    M_A(t)=-N_A(t)-6P'(t).

Neither resulting interval contains zero. Since

    A-1=M_A/(6P'),

their signs determine `A>1` or `A<1` rigorously throughout the respective root
interval. The intervals also avoid `x=0`, so the sign of `x` is immediate.
All these calculations are exact rational arithmetic; no rounded numerical
test is used to classify a root.

The first five intervals have `x<0`. Of the five positive roots, only the
second, indexed 6 when all ten are indexed from zero, has `A>1`:

| Root index | Approximate x, for orientation | Exact sign of A-1 |
| --- | --- | --- |
| 5 | 0.00621450851924 | negative |
| 6 | 0.02261280232430 | positive |
| 7 | 0.13946279635818 | negative |
| 8 | 0.23271986839213 | negative |
| 9 | 1.09696106911357 | negative |

The exact rational intervals and sign certificates are saved in
`runs/fourth_complete_rur.json`; the verifier ends with
`EXACT_RUR_STURM_ONE_PHYSICAL_ROOT_PASS`. Hence exactly one parameter triple
in the stipulated physical domain permits fourth-order completion.

### Closure

`pressure_fourth_candidate_cert.py` separately validates a root of the three
equations in a box of radius `10^-30` about the displayed point, with `A>1,x>0`,
using an interval Newton contraction. By the uniqueness just proved, that
validated root is the unique physical triple.

The same script integrates the Bishop-frame closing problem with a rigorous
Taylor tail bound, enclosing the half-period symmetry-axis displacement. Its
scalar triple product, recorded as `half_period_skew` in
`runs/pressure_fourth_candidate_cert.json`, avoids zero. Thus the two
half-period rotation axes are skew. Their half-turn composition is a screw
motion with nonzero translation, so no positive integer power closes the
curve. A closed nonconstant-curvature member would have length an integer
multiple of its curvature period, and is therefore impossible here. This
proves the asserted nonclosure and excludes all closed members of the family
at fourth order. QED.

## Reproduction

1. `swarm/sw run X31 swarm/X31/fourth_complete_prepare.py` regenerates the
   characteristic-zero ideal input.
2. Run `Singular -q swarm/X31/fourth_complete_dimension.sing` with cores 6-11,
   bounded timeout and memory, saving stdout under `swarm/X31/runs/`.
3. `swarm/sw run X31 swarm/X31/fourth_complete_rur.py` verifies the exact
   representation, Sturm root count and all physical signs (under one second).
4. The independent validated geometric calculation is
   `pressure_fourth_candidate_cert.py`; its proof and output belong to the
   accompanying pressure-family/closure work.
