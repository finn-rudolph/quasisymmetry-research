Last updated 2026-11-21 19:12 by X38 (Codex)

# X38 result: h=3 plane decided at nominal stage11 modulo two primes

**D1 achieved as a CLAIM:** there is no invariant nominal-stage11 jet with
**h=3 and g*s!=0**, over the algebraic closure of either **Fp for
p=2147483647 or p=2147483629**. The remaining conic is `[1]` at both primes.
Combining it with the three global certificate identities and the separately
closed g=6,-12 lines covers the entire guarded plane.

This is **one original exporter chain**, with independently written
specialization, Singular point identities and Python-integer identity checks
as sample cross-checks. It remains unrefereed **CLAIM**, not a characteristic-zero
proof. It does not establish the finite stage10 statement on the whole plane,
other h-planes, or all parameters. The higher nominal stage serves the analytic
field implication specified by the brief; no analytic family is constructed.

## Conic decision and controls

Use the SAME per-prime stage11 core as the certificates (all52 rows), substitute
g=t, h=3, s=(t-24)(t+42)/(48t), clear only powers of the guarded t, and invert
H=t(t-24)(t+42). Kummer weights on (s1v,nr2,nr3,ni2,ni3) are(4,2,6,4,10);
the parameter and inverse variable have weight1. All rows are retained.
The doubling relative to the successful line weights follows M61's measured
line observation; the earlier 90-second CORE10 attempt had used smaller weights.

msolve0.11.0 accepts prime characteristic **p<2^31**, so both requested primes
fit. Actual guarded-point smoke tests at BOTH primes return the right
characteristic and a non-unit basis of degree1. No replacement prime or
characteristic-zero fallback was used. Inputs use qslib's strict writer and
linter, with positive reduced coefficients below p; no fractions are written.

All104 direct coefficient checks (52 rows at t=11,17) pass at each prime.
Planted shifted-row systems, pinned to a nonzero guarded point, give exactly
vdim1920=product(weights). Deterministic `-l2` and the target's `-l44` yield
identical full planted bases at both primes. These controls check the writer,
guard and Kummer implementation; they are not independent jet exporters.

Target options: `-g2 -l44 -m300 -t1`, solver timeout1800s, one6GB process at a
time through `SW_MEM_GB=6 SW_TIMEOUT=1860 swarm/sw run X38`. Both runs finish
normally with reduced basis `[1]` and no timeout:

| Prime | Basis | Runner monotonic time | Solver CPU time | Reported peak |
|---|---|---:|---:|---:|
| 2147483647 | [1] | 782.45 s | 777.42 s | 1.233 GiB |
| 2147483629 | [1] | 807.50 s | 804.53 s | 1.233 GiB |

P1 has a recorded clock discrepancy: msolve's realtime elapsed2696.41s and the
driver's time.time total2718.08s disagree with the runner's monotonic782.45s
and CPU777.42s. The observed date jumped between polls. The configured1800s
monotonic cap did not fire; the cause of the clock discrepancy was not established.
All original timing fields are preserved, rather than silently conflated.

Evidence: `runs/conic11_heavy_P.txt`, `.solver.txt`, `.gb.txt`, and the COMPLETE
input `.ms.gz` (under2MB each; decompressed hashes match the run). The exact
metric/hash summary is [conic_final_summary.txt](runs/conic_final_summary.txt).
Generator: [conic_final.py](conic_final.py); substitution implementation:
[conic10.py](conic10.py). Local reproduction commands are in cluster/README.md.

**Independent actual-point checks PASS at both primes.** At P1 the point is
the actual residual cover hole (g,s)=(1266654004,748658343); at P2 it is the
conic sample g=11,s=-689/528. The separate writer directly specializes all52
source rows, uses Singular's native weighted order(2,1,3,2,5), obtains lift
cofactors, and verifies sum C_i*f_i=1 in Singular AND with independent Python
integer dictionary multiplication. A one-coefficient cofactor fault is rejected
by the latter checker. Files: `runs/conic_point_P.txt`, `.singular.txt` and
`.sing`; script [conic_point_crosscheck.py](conic_point_crosscheck.py).
These sample checks do not independently decide the full conic or replace
the shared original source reduction.

## Exactly how the plane is covered

| Parameter case on h=3 | Why it is covered or excluded |
|---|---|
| g*s=0 | Outside the statement's guard; no closure claimed there |
| g=6 or g=-12, s!=0 | Earlier CORE10 `[1]` on EACH ENTIRE line at these SAME two primes, hence also stage11; runs/wline_P_G.txt |
| Other guarded points where some recovered raw D_i!=0 | Its globally verified identity excludes a stage11 jet |
| Common zeros of all three raw D_i, off those lines | Exact residual classification puts all2317 points on48gs=(g-24)(g+42); the new whole-conic `[1]` excludes them |
| Residual point(-48,0) | Excluded by s=0; it is off the conic |
| Conic parameters t=24,-42 | Precisely its s=0 points, excluded by the guard |
| t=0 | g=0 is excluded; it is not an affine point of this conic at either prime |

The conic run does NOT exclude g=6 or-12; its nonzero-s intersections with those
lines are included. h=0 is not a point of the fixed h=3 plane. The complete
conditional algebra, including inverse-variable compatibility and the
faithfully flat Kummer substitution, is in [conic_closure.md](conic_closure.md).
The three-curve residual proof is [residual_theory.md](residual_theory.md).
All reasoning is over the algebraic closure, so extension-field points are covered.

The earlier OPEN residual analysis is preserved below as the input to this
closure. It identified certificate-cover failures, not jet solutions; the new
conic decision now excludes every one at nominal stage11.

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

## Residual costs and the earlier90-second failed attempt

| Local operation | Measured cost | Evidence |
|---|---|---|
| Saved-resultant gcd, residual factorization, leading-row tests | 44.4s /43.9s, about584MiB; factorization itself3.65s /3.10s | runs/residual_factor_P.txt |
| Direct fibre, P1 linear factor | 0.309s | runs/residual_fibre_calibration.txt |
| Direct fibre over degree1649 extension | 245.77s, about571MiB; both pair gcds and triple gcd linear | same; runs/fibres_2147483647/factor_005.txt |
| Exact conic substitution and exhaustive residual shortcut | 5.25s /5.43s including loading/stripping, about171MiB | runs/conic_check_P.txt |
| Independent actual rational/special fibres | 10.89s /9.94s, at most330MiB | runs/independent_fibre.txt |
| Original CORE10 equations on whole conic, P1 only | timeout90.03s, about704MiB, NO ANSWER | runs/conic10_2147483647.txt |

Every residual-analysis run used the default3GB through `swarm/sw run X38`, one heavy process at
a time. The residual shortcut checks all factors at both primes, so a cluster
extension-fibre request would duplicate completed work. Native degree1649 timing
is an actual common-root case, not just a random-polynomial benchmark.

The capped conic probe substitutes g=t,h=3,s=(t-24)(t+42)/(48t) into all19
CORE10 rows, clears only powers of the guarded t, uses the surjective Kummer
weights(2,4,1,3,2), and imposes t(t-24)(t+42)!=0. All38 coefficient comparisons
at t=11,17 pass before msolve. The generated system has20 polynomials and
parameter degree at most38. msolve(-g2,-l44,-m300,1thread) reached degree22
matrices before the90-second cap. Its output is empty: **neither unit nor nonunit
was established**. At the earlier stopping point the second CORE10 prime was not run after this failed cheap gate. The subsequently authorized stage11 run above closes both primes.
`conic10.py` and its log preserve the exact inputs/hashes for a future structural
investigation; this is not a claim that every conic formulation is infeasible.

Two corrected reporting errors are retained in `runs/residual_fibre_logging_error.txt`
and `runs/residual_structure_type_error.txt`: a logging keyword collision and a
FLINT-integer JSON conversion. Neither produced mathematical evidence.


## What this says about the structure

**CLAIM, exact at the two stated primes on h=3:** A and C share the conic
48gs=(g-24)(g+42). B does not vanish identically there; it cuts the common locus
to the2317 finite points described above. Thus the three certificates fail
together at those points ON the conic, not along the entire conic. Their finite
base locus has now been closed by the original nominal-stage11 equations.
Replacing C by C+2B repairs a zero pair resultant but cannot remove F=B=0.

There is a further **exact sample observation, CLAIM**: the verified1206-term
point lift at the actual P1 residual point has EXACTLY the original local
1206-column learned support, generator by generator and monomial by monomial.
The P2 conic sample matches its own original learned support too. Evidence:
[conic_point_support.txt](runs/conic_point_support.txt), with complete support
copies in `runs/conic_learned_support_P.txt` and the independently checked
cofactors above. Thus the P1 hole is not a failure of the FULL support to
express1 on that fibre, despite all three selected denominators vanishing.
This does not assert a regular certificate near that point or on the entire
conic: fibre consistency at a rank drop is weaker (theorem.md section4).

The proposed extension **16hgs=(g-8h)(g+14h)** agrees with the measured conic
at h=3, but is not established for other h. It has ordinary total degree3 in
(h,g,s). The different homogeneous quadric **48gs=(g-8h)(g+14h)** has the same
h=3 slice. The full core has no known scaling symmetry selecting an extension.
Accordingly no all-h quadric or surface is claimed from this one plane.

The requested comparison is recorded with source references and exact fixed-plane
intersections in [quadric_records.md](quadric_records.md):

| Record | Relation to the observed conic |
|---|---|
| M31 degree-drop planes h=s,4h+5g=0,g=2h,2h+s=0 | Proper intersections onh=3; none is the conic; the sampled planes were not a complete discriminant |
| M46 boundary curves and rank factors | Objects over parameter space; listed factors and chart/collision planes do not identify this conic; no escaping-jet interpretation follows |
| X39 planes5h+4s=0 andg-4h+4s=0 | Proper intersections, not equality; the accepted interpretation concerns frozen transfer, not nonlinear jet existence |
| M64 dictionary | The accepted syzygy12D[0,3,0]=(g-8h)D[0,0,1] shares one named factor; no g+14h factor or complete conic relation was identified |

**Meaning visible:** this is a low-degree factor of two chosen square certificate
sections, with their finite base locus removed by another local original-equation
calculation. **Meaning still open:** why that factor occurs, whether it is
intrinsic to a larger certificate module or a stage9 discriminant, and whether
an analogous surface occurs on other h-planes. The existing dictionary does not
settle these questions. No nonlinear geometric explanation or global scaling
law is inferred from the matching small coefficients at two primes.

The finite stage10 plane, other h-planes, characteristic zero and an intrinsic
explanation remain open. Earlier weighted-support measurements and exact
conditional lemmas remain in NOTES.md, theorem.md and closure_theory.md.
No new cluster request was registered. All local runs have finished; X38 stops.
The final tracked-file audit passes for221 source/evidence files, including
compressed inputs and Singular scripts: none missing or over2MB
([record_check.txt](runs/record_check.txt)).
