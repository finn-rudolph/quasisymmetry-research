Last updated 2026-11-21 19:00 by X38 (Codex)

# Conditional closure of the h=3 plane through its residual conic

Evidence level: exact conditional algebra, unrefereed. The computational
hypotheses are separately recorded as CLAIMs, with their primes and stages.
This argument does not turn a finite-field decision into a characteristic-zero
theorem or a stage11 decision into the finite stage10 statement.

## Rational substitution preserves exactly the guarded conic system

Let k be either of the stated prime fields, p=2147483647 or2147483629, and
let x be the five jet variables of the chosen core. Set

    N(t)=(t-24)(t+42)/48,     H(t)=t(t-24)(t+42).

The map g=t, s=N(t)/t identifies the conic48gs=(g-24)(g+42) on g*s!=0 with
Spec k[t,H^(-1)]. Indeed g must be nonzero, the equation then uniquely gives s,
and s!=0 is equivalent to N!=0. Conversely those three inverses make the map
and its inverse t=g regular. The constant48 is a unit at both primes.

For a source row f(h,g,s,x), substitute h=3 and write each parameter monomial
h^a g^b s^c as3^a t^(b-c) N(t)^c. The program takes

    L_f=max(0,max_terms(c-b))

and writes t^(L_f) f(3,t,N(t)/t,x). Every exponent is nonnegative. Since t is
invertible in the domain, multiplying different rows by these different powers
changes neither the localized ideal nor its zero set. No non-monomial content
is divided away. All19 CORE10 rows or all52 nominal-stage11 rows are retained.

The stage11 cores are the same characteristic-specific, hash-pinned cores as
the global certificates. Their pivots have only h,g,s factors. At h=3 these
are units on the domain just identified; there is no extra pivot exception.
The independent direct coefficient evaluations at t=11,17 check every row
against its source expression and logged clearing exponent. They are controls,
not a replacement for the explicit substitution formula or the source reduction.

Next put x_j=y_j^(w_j), leaving t unchanged, for positive integer weights w_j.
The extension k[x,t,H^(-1)] -> k[y,t,H^(-1)] is free with basis
product_j y_j^(a_j), 0<=a_j<w_j; it is faithfully flat. Hence a localized ideal
is unit if and only if its extended ideal is unit. Equivalently, over an
algebraic closure every x_j has a w_j-th root. The explicit inverse row
z*H(t)-1 implements the localization and is transformed consistently (it has
no jet variables). Thus a correctly parsed reduced basis[1] for the written
system decides the entire guarded conic, including extension-field points.

The guard removes t=0,24,-42 only. The last two are precisely the s=0 points
of the conic. At g=0 the affine conic equation is inconsistent because its
right side is-1008, nonzero at these primes. The boundary point(-48,0) from
the residual calculation is off this conic and is excluded by s!=0 separately.
The run does not invert g-6 or g+12, so their nonzero-s conic intersections
are included in its domain.

## Combining with the completed certificate campaign

Fix one prime, and suppose the following four hypotheses are verified there:

1. Each of the three recovered raw denominators D_A,D_B,D_C has a global
   identity D_i=sum_j U_ij f_j in the nominal-stage11 core over the h=3 plane,
   allowing the standard inverse row rho*(3gs)-1 among the generators.
2. The exact stripping and residual classification of residual_theory.md hold:
   off g=0,6,-12,s=0, the common zero set of D_A,D_B,D_C consists of the2317
   points Qoff(g)=0,48gs=(g-24)(g+42).
3. The entire lines g=6 and g=-12 with s!=0 have unit CORE10 ideals at this
   prime, and stage11 invariant-jet conditions contain those of stage10.
4. The guarded conic system of the nominal-stage11 core has reduced basis[1].

Then there is no invariant nominal-stage11 jet with h=3 and g*s!=0 over the
algebraic closure of k.

Proof: take a hypothetical such jet. If g=6 or-12, its truncation contradicts
hypothesis3. Otherwise every f_j vanishes at the jet, so each identity in1
forces D_i(g,s)=0. Hypothesis2 places its parameters on the guarded conic.
The source reduction and rational substitution above map it to a zero of the
system in4, after taking Kummer roots and setting z=H^(-1). The unit ideal
has no zero, a contradiction. All parameter cases in g*s!=0 are covered. QED.

For the inverse-row convention in hypothesis1, initially set rho=(3gs)^(-1).
Under the conic map and z*H=1, it can equivalently be set to rho=16*t*z:
3gs=3N and (3N)*(16tz)=H*z=1. Thus the plane certificate's inverse variable
and the conic solver's inverse variable are compatible despite their different
guard polynomials. No certificate identity needs to omit the inverse row.

If the conic unit decision is at stage10 instead, the same conclusion follows
by truncation in the last step. In neither case do the stage11 global
certificates imply the finite stage10 statement on the rest of the plane.
The proof must be applied separately at each prime with that prime's own data.
It does not cover h=0, other h-planes, or characteristic zero.
