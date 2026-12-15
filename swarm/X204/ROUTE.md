# How the X204 modules fit together

All module names below omit the prefix `QS.Proofs.TransverseInv`. The namespace
is `QS.RankTransverse.V`. For proof status see the lane notes and final result.

## From the frozen equations to a differential field

1. `Model` works in the differential algebra of smooth functions on the
   interval from `QS.Lib.RankDiskRiccati`. The tilt is X = −s, the speed
   is p − X, r = 1/K, and T = τ − I + r. The reciprocal r is a separate
   variable with K r = 1. This avoids inverses in the smooth algebra.
2. `gen.py` writes the actual V equations and the mapping and evaluation
   lemmas for the triangular solves. `System` retains all six rows. The
   solved z column is part of these expressions at each degree. No profile
   satisfying InV is discarded. Taylor expansion at any point of the open
   interval maps the smooth algebra to a real formal power series algebra,
   with D the ordinary formal derivative. The next map is to complex Laurent
   series, so in particular any nonzero norm is invertible there.
3. `reduce.py` with `grade.py`, `linear.py`, `finalrow.py` expands the equations
   over a differential field. `correct.py` with `nrow.py` gives the four
   differential multipliers from X157/vcheck. For each comparison modulo
   K r = 1 the proof supplies the cofactor, or reduces directly by the unit
   equation. The degree partitions are checked again at recombination. The
   proof needs only the original recurrence, field arithmetic and the
   differentiation rules.
4. `Correct` keeps Q,C,M,N and also the original six rows. `Orbit` uses Q
   and C to close the field adjoined by K,X,p,T,Dp,DT,T D²p−p D²T.
   The projection onto (p,T) is available from Q and the signed transverse
   projection is already the last generator. The derivative of the last
   generator uses C. This avoids polar angle coordinates.
5. `Assemble` and `Glue` turn the conclusions at all Taylor centers into
   smooth local conclusions. If at least one of the two conserved quantities
   has a nonzero derivative, shrink to an interval where at least one
   derivative is nonzero everywhere. All centers there give repeated-root
   laws. Taking derivatives with respect to K shows the polynomial of
   degree at most three is unique and common on that interval. This argument
   needs no analytic continuation or assumption that a flat function vanishes
   in a neighborhood.

## Constant K

Here p = X. If DT ≠ 0 then T is transcendental over the kernel of D.
Take an order with T a pole, trivial on this kernel. K, r and all profile
coefficients are integral at the place. Set E = 1/T, A = E X and B = E² DT.
Under E D we have
```
(E D) E = −B E
(E D) A = A² − A B + 2r E − r² E².
```
Q solves for E³ D²T, so (E D) B is also polynomial. This accounts for
the triangular substitutions in `Scale*`. Take C,M and both of their
derivatives in this normalized system, together with N. Only after these
differentiations are the polynomial equations passed to the valuation ring.
No compatibility of the valuation with D is needed.

The polynomial obstruction is `Equations.impossible` in `Local`. First
projectivize A,B. The equations from C,M exclude the line at infinity.
In the finite plane the five equations force A = B = 0 or A² = −1, B = A
in the residue field. At the origin use weights 2,1,1 for E,A,B, comparing
E with A² and B² in the valuation ring. In the other case C,M force both
A²+1 and B−A+2rAE to be divisible by E². Divide the remaining equations
to this order. Linear elimination gives K = 0 in the residue field, against
K r = 1. The two generators are `fixed.py` and `face.py`.

## Moving K

The two algebraic targets are G and X over the field obtained by adjoining
a square root of −1 and K to the reals. Indeed E = D/(p−X) preserves this
base and its relative algebraic closure. Riccati gives
```
T = (K E X / 2) p + K (r² − X² − X E X) / 2.
```
Since p² + T² = G ≠ 0 the line gives a nonzero polynomial in p. This is
the reduction in `Conic`. Once all three components are algebraic, the
whole orbit is algebraic by differentiation of minimal polynomials. Thus
the place power rule of `QS.Lib.MomentFieldLocal` applies at any ambient
order whose restriction to the orbit with i adjoined is nontrivial.

### Finite nonzero curvature

The order function o has values in the rationals. H = 1/u where u is the
factor in the power rule and θ = o H. The i-th jet of a nonzero f multiplied
by Hⁱ/f is integral with residue the falling product of o f, o f − θ, …
through i factors. The proof in `Falling` uses the power rule separately on
each successive derivative, so u need not be a function on the curve.

Use Riccati to collect the TG term in 3Q. With G a pole the two terms to
compare away from resonance are 4D²G and 2X²G. The angular term is controlled
by factoring G using the two signs of i. For the remaining cases the frame
in `Frame` has E = 1/p, U = H p, Z = E X and V = p(p−I T) with I a choice
of sign of i such that p+I T is a pole of the same order as p. The I in
this expression is distinct from the real profile coefficient d.I.
At bounded X with p a pole, g = o G ≥ 0, m = o p < 0 and U is small.
The signed Q and C are linear combinations of V and U with regular
coefficients. The second coefficient of Q reduces to 2 K m, hence
g ≤ θ + m. The determinant of the two rows reduces to
```
48 I K m (g−θ) [g(g−m−3θ) + 4θm].
```
The two nonconstant factors are strictly negative in this range.

At resonance o X = −θ < 0, Riccati gives o T ≥ −2θ. At equality the
leading Q and C give inconsistent equations after using Riccati. Thus H X
reduces to −θ. If G has a pole, Q gives (2g−θ)(g+2θ) = 0. At g = −2θ,
the ordinary C forces the leading T to vanish, which contradicts N.
For G regular the four signed equations give the linear system in
X157/poles with v = 2 times the residue of V. `signjets.py` generates the
signed polynomial checks. `weighted.py` generates the ordinary ones.

### Ends and compactness

At K = 0 the drift of s = X − I/K is Ds = s² + 2I(p−I T)/K. Thus
o s ≥ 0 and θ ≤ o K imply regularity of p−I T. The d = 2 exception can
be kept until global compactness, since then G is regular at all ends.
At infinity the bounded and fast estimates make both proposed invariants
regular. A linear end forces every end to be linear with the same y by
the real profile equalities. The required common coefficients are stated
in `Lift`. A nonzero slope gives a coordinate built from K(T−t) or K(p−2X).
The lack of such a slope is treated by `Flat` and `FlatQ`.

To see that a regular real formal series is constant, a nonzero derivative
would give an ambient pole trivial on the kernel of D. Once the derivative
vanishes the series is real constant by its coefficients. In particular
there is no need to identify the field of constants of an abstract
function field with the complex numbers.

## Reproducing the identities

The generated modules are ordinary Lean source tracked in git. Each
generator compares the full source bytes with the tracked files when
run with `--check`. It also prints SHA-256 hashes. Run these from a
checkout with the repository Python environment and X157's disk.py.
In a separate worktree use its absolute paths for the scripts and
the main checkout's wrapper if only that checkout has the venv.

```sh
for g in gen reduce correct fixed face polar signjets weighted
do
    PYTHONPATH="$PWD/swarm/X157" SW_THREADS=1 swarm/sw run X204 "$PWD/swarm/X204/$g.py" --check || exit 1
done
```

The generator responsible for an individual module can be found in this
output. All the writers share the header and emitting function in
`gen.py`. Use `reduce.py` for the raw solves and their parts, `correct.py`
for the differential subtractions, `fixed.py` for the scaled equations,
`face.py` for their initial polynomials and chart identities, `polar.py`
for the lower terms of the orbit system, `signjets.py` for SignedQ through
SignedN and InitialQ through InitialN, and `weighted.py` for the ordinary
weight tests. The profile-degree decomposition used in the last two
scripts is the one from `grade.py`, with degrees three and above together.
In the signed test, collecting by powers of U also separates the identities
for the coefficients at the first two orders in E.

For the 141 emitted modules the SHA-256 of the hash lines, filtered by
`grep -E '^[0-9a-f]{64} '` and sorted by `LC_ALL=C sort -k2`, is
`c1606f1d08f950c289e6f16b81ba42c6bd3c4fec3bfae667d97d857888fc89ad`.
