Last updated 2026-11-21 15:58 by X38 (Codex)

# X38 result: plane OPEN; every residual fibre classified at both primes

**The h=3, g*s!=0 nominal-stage11 plane remains OPEN at both primes. D1 is not
achieved.** The six recovered certificate identities pass, but this particular
three-certificate cover misses exactly **2317 distinct parameter points** over
each algebraic closure, after the previously closed g=6,-12 lines are removed.
Every remaining point lies on the same simple rational conic

    48*g*s = (g-24)*(g+42).

These are common zeros of certificate denominators, **not exhibited jet solutions**.
All residual fibres have now been checked locally and exhaustively. No further
cluster fibre job is needed. A capped attempt to close the original equations
on the conic timed out; no additional campaign or request was registered.

All modular conclusions here are **CLAIM**, computed in exact finite-field
arithmetic and not formally refereed. An independently written Python-integer
engine checks the actual rational fibres at both primes. The proof of the
exhaustive residual shortcut is written in [residual_theory.md](residual_theory.md).
Neither two-prime agreement nor these slice computations establishes a result over Q.

## Inputs, stripping, and the resultant gcd

Primes are P1=2147483647 and P2=2147483629. Write A,B,C for the recovered
degasc, degasc_rev, degasc_r7 denominators after removing their complete factors
on the excluded or separately closed lines:

| Section | Removed factor | Remaining s-degree | Remaining g-degree | Remaining total degree |
|---|---|---:|---:|---:|
| A | s^9 g^5 (g-6)^2 (g+12) | 1084 | 1390 | 1566 |
| B | s^9 g^6 (g-6)^2 (g+12) | 1087 | 1396 | 1573 |
| C | s^9 g^6 (g-6)^2 (g+12) | 1085 | 1396 | 1571 |

The table holds at both primes. Raw denominators vanish on those entire lines;
the fibre descriptions below refer to the **stripped** curves.

The campaign computed R0=Res_s(A,B) and R1=Res_s(A,C+2B), with degrees2192826
and2192834 at both primes. Their monic gcd is

    G = g^118026 (g-6)^113 (g+12) (g+48) Qoff(g),
    deg G = 120458,   deg Qoff = 2317.

The residual Qres=(g+48)Qoff is squarefree. Its complete irreducible factor
degrees are:

| Prime | Factor degrees, each with multiplicity 1 |
|---|---|
| 2147483647 | 1, 1, 3, 7, 657, 1649 |
| 2147483629 | 1, 2, 2, 2, 2, 4, 4, 7, 14, 21, 32, 37, 54, 174, 179, 243, 710, 830 |

Thus the total degree, squarefreeness, removed multiplicities and geometric
description agree; the irreducible splitting patterns differ. No identification
of factors across different finite fields is claimed. The root g=-48 occurs at
both primes. The other linear root at P1 is g=1266654004.

Exact coefficients, multiplicities, source hashes, and leading/constant-row
tests are committed in [P1 factors](runs/residual_2147483647.factors.txt) and
[P2 factors](runs/residual_2147483629.factors.txt). Short measurement logs are
`runs/residual_factor_P.txt`. All copied input hashes agree with the cluster merge
logs; all three global identities at each prime identify the same core and plane.
The six copied manifests are `runs/cluster_identity_P_ORDER.txt`. The original
sanitized job logs are in `rounds/R9/cluster_out/X38_plane_closure/`; JOBS records
the completed request. Large regenerable arrays remain ignored under work/.

## Why the residual represents genuine common points

Actual bivariate gcds at both primes give

    gcd(A,B)=gcd(B,C)=1,
    gcd(A,C)=F=gs-(g-24)(g+42)/48.

The triple gcd is1, but the first and third sections share F. Put
N(g)=(g-24)(g+42)/48. Exact substitution gives

    g^1084 A(g,N/g) = 0,
    g^1085 C(g,N/g) = 0,
    T(g) := g^1087 B(g,N/g) = c*g^332*(g-6)*Qoff(g),  c!=0.

Here deg T=2650 and gcd(Qoff,g*N)=1. Hence every root alpha of Qoff yields
the common point (alpha,N(alpha)/alpha), with nonzero s. The remaining residual
root g=-48 has the common point s=0; it is off F, whose root there would be -3/16.

There are **no leading-coefficient drops on any residual factor**, for A,B,C
or the mixture C+2B. For an irreducible factor q of Qres, Sylvester-matrix Smith
form over the DVR Fp[g]_(q) bounds the triple fibre-gcd degree by
min(v_q(R0),v_q(R1))=1. The exhibited point is therefore the **entire** triple
fibre, even over further extensions. This proves completeness without repeating
large extension-field Euclidean algorithms. Full hypotheses and proof are in
[residual_theory.md](residual_theory.md), Lemmas1-2.

Consequently, off g=0,6,-12 the stripped intersection consists of exactly2318
distinct affine points: the2317 conic points and (-48,0). None of its projection
factors is merely a coincidence of two unrelated pair intersections or an infinity
artefact. After also excluding s=0, exactly2317 remain. The squarefree resultant
gcd also makes this localized three-curve intersection reduced; this says nothing
about the scheme of jets.

Evidence: `runs/pair_structure_P.txt`, `runs/conic_check_P.txt`, and
`runs/conic_fibres_P.txt`. The last files store Qoff and the exact s-value polynomial
modulo every irreducible factor, so every conjugate orbit is explicitly represented.
Direct native checks at P1 on the linear and degree1649 factors agree with the
shortcut, including the full linear gcd coefficients. The rational common point
is (g,s)=(1266654004,748658343).

## What the large excluded multiplicities mean

Independent Python-integer stripping, Horner evaluation and polynomial Euclid
agree coefficientwise with FLINT on every rational residual fibre and on g=0,6,-12
at both primes. The formal s-degrees are (1084,1087,1085).

| g | Actual degrees of (A,B,C) | gcd(A,B,C) in Fp[s] | Common infinity root of the two formal resultant pairs? |
|---|---|---|---|
| 0 | (663,669,666) | s^23 (s+5/24) | Yes, both pairs lose leading degrees |
| 6 | (1084,1086,1085) | s^11 (s+3) | No: A retains its degree |
| -12 | (1084,1087,1085) | s | No |

Thus every removed projection location also has genuine finite common points
of the stripped curves. At g=0 these are s=0,-5/24, together with common roots at
infinity in the formal homogenizations. The huge exponent118026 is a resultant
valuation; its finite/infinite contributions have **not** been separately computed.
At g=6 the finite points are s=0,-3; at g=-12 the only point is s=0. The exponents
118026,113,1 are not numbers of distinct points. At g=6,-12 the pair-gcd degrees
match the triple-gcd degrees, so those projections need no unrelated-pair collision
to explain their presence.

Evidence: [independent fibre checks](runs/independent_fibre.txt), generated by
[independent_fibre.py](independent_fibre.py). The whole g=6,-12 jet lines, s!=0,
already have CORE10 unit-ideal CLAIMs at these same two primes; their logs are
`runs/wline_P_G.txt`. The g=0 and s=0 lines are outside this plane's guard.

## Cost, checks, and the bounded failed closure attempt

| Local operation | Measured cost | Evidence |
|---|---|---|
| Saved-resultant gcd, residual factorization, leading-row tests | 44.4s /43.9s, about584MiB; factorization itself3.65s /3.10s | runs/residual_factor_P.txt |
| Direct fibre, P1 linear factor | 0.309s | runs/residual_fibre_calibration.txt |
| Direct fibre over degree1649 extension | 245.77s, about571MiB; both pair gcds and triple gcd linear | same; runs/fibres_2147483647/factor_005.txt |
| Exact conic substitution and exhaustive residual shortcut | 5.25s /5.43s including loading/stripping, about171MiB | runs/conic_check_P.txt |
| Independent actual rational/special fibres | 10.89s /9.94s, at most330MiB | runs/independent_fibre.txt |
| Original CORE10 equations on whole conic, P1 only | timeout90.03s, about704MiB, NO ANSWER | runs/conic10_2147483647.txt |

Every run used the default3GB through `swarm/sw run X38`, one heavy process at
a time. The residual shortcut checks all factors at both primes, so a cluster
extension-fibre request would duplicate completed work. Native degree1649 timing
is an actual common-root case, not just a random-polynomial benchmark.

The capped conic probe substitutes g=t,h=3,s=(t-24)(t+42)/(48t) into all19
CORE10 rows, clears only powers of the guarded t, uses the surjective Kummer
weights(2,4,1,3,2), and imposes t(t-24)(t+42)!=0. All38 coefficient comparisons
at t=11,17 pass before msolve. The generated system has20 polynomials and
parameter degree at most38. msolve(-g2,-l44,-m300,1thread) reached degree22
matrices before the90-second cap. Its output is empty: **neither unit nor nonunit
was established**. The second prime was not run after this failed cheap gate.
`conic10.py` and its log preserve the exact inputs/hashes for a future structural
investigation; this is not a claim that every conic formulation is infeasible.

Two corrected reporting errors are retained in `runs/residual_fibre_logging_error.txt`
and `runs/residual_structure_type_error.txt`: a logging keyword collision and a
FLINT-integer JSON conversion. Neither produced mathematical evidence.

## What this says about the structure

**CLAIM, exact at the stated primes:** the apparent degree2318 projection problem
is a degree2317 finite intersection on a rational conic, plus one boundary point.
The third section shares that conic with the first. Replacing C by C+2B makes an
anchored resultant nonzero, but does not improve the three-certificate cover:
Res(F,C+2B)=2Res(F,B), so the points F=B=0 necessarily survive in both resultants.
Triple bivariate gcd1 rules out a common curve, not a finite base locus.

**Heuristic next ideas, not new requests:** study why this specific conic divides
the two chosen sections; test whether an additional section or a larger support
removes its finite base locus; or reformulate the original equations restricted
to s=N/g before another elimination. A fourth section would only need checking
on the finite algebra Fp[g]/(Qoff), rather than recovering another full plane curve,
if a suitable identity can be constructed there. No cost or existence guarantee
for that identity is claimed. The conic itself is not an intrinsic obstruction
merely because it occurs in two selected denominators.

Unexplained: the source of this small conic in the selected square sections;
the valuation118026 at g=0; whether any of the2317 parameter points supports an
original jet; and whether a support change removes them uniformly. Agreement
of the conic coefficients at two primes motivates structural analysis over Q
but is not a lift or proof over Q.

Earlier work remains in NOTES.md, theorem.md, closure_theory.md and their linked
logs: weighted stage11 supports reduced the line denominator degrees to1583/1591;
the global identities were recovered with a deterministic degree bound; and the
four full resultants completed in about2h each. Those achievements do not settle
finite stage10, all parameter planes, or characteristic zero.

The completed request and local replay commands are in
[cluster/README.md](cluster/README.md). There are no pending X38 requests and no
active local run. The user-requested residual investigation is complete; X38 stops
with this precisely described OPEN branch.

Final read-only index audit:194 source/evidence files tracked, none missing or
over2MB ([record_check.txt](runs/record_check.txt)). No git subprocess, network or
package installation was used by the lane.
