# X32 exact invariant MHS pipeline audit

Status: architecture audited; `symbol.py` implemented. Root ran the
independent `pipeline_validate.py` audit successfully at both primes
(about three seconds). All original rows and every top-symbol column
matched at stages 3, 6 and 12; six modular specializations of the exact-Q
generic Z6 chart passed. No existence or exclusion conclusion follows.
This helper performs no synchronization.

## The recommended algebraic model

Use M19's Cartesian levels, not the vacuum potential levels:

    p_n has level n; B_n has level n+1;
    c_n has level n+1; d_n has level n+2.

At stage L include every allowed invariant coefficient through level L.
Thus both c_(L-1) and d_(L-2) are present. In particular c_(L-1), although
its top-symbol column is zero, is a legitimate free profile coefficient.
Fix exactly X27's first/second jet. Above level two, make no profile
specialization. Involutive parity is p even, Bx odd, By and Bz even under
(x,y,z) -> (x,-y,-z); all profile coefficients are invariant.

For a polynomial implementation use X24's division-free system. Put

    F=B.B, N=C(p)B+grad p cross B,
    E1*=F curl B+N+D(p)FB,
    E2=div B, E3=B.grad p, Q*=N.grad F.

Retain E1*, E2, Q* through degree L-2 and E3 through degree L-1.
This is the same finite-stage ideal as M19's E1,E2,E3,Q at F0=1:
E1*=F E1 and Q*=F Q, and multiplication by a truncated series with
constant term 1 is an invertible triangular linear map on coefficients.
Indeed at degree d, (FE)_d=E_d+sum_(i=1)^d F_i E_(d-i), and induction
in d proves equality of the coefficient ideals in both directions.
The formal inverse involves no division by a variable. Thus this
replacement preserves the finite-stage zero scheme, not merely its
solutions at selected numerical points.

`swarm/X24/core_export.py` already constructs these equations as exact
integer circuits. `swarm/X24/chart29_export.py` supplies a small
polynomial-series implementation and analytic top-symbol assembly.
Its hardcoded generic seed is not invariant and must be replaced by
X27's P1 normal form; its Q symbol contains 4*d_z Bz because that file
uses C0=2. X32 requires -2*d_y Bz+2*c*d_z Bz.

## Exact symbol and affine response

`symbol.py` implements the analytic top symbol in the normalization
B0=e_z, dp0=e_x, C0=c, u0=(0,-1,c). It imports no script with top-level
computations. API:

    ri, ci, A, M, piv = invariant_symbol(S, level, c)

Here S may be a Cart(N) descriptor object; ri and ci retain all invariant
rows and columns. M is the exact-Q RREF of [A|I]. Its right block T
satisfies T*A=M_left and is invertible because [A|I] has full row rank.
The first rank(A) rows determine pivot coefficients; all remaining rows
are the complete cokernel compatibility equations. The raw full symbol
has zero rows coming from syzygies, which should be kept in validation.

For a current lower jet set only the as-yet-absent new level to zero,
evaluate its forcing b, and retain the conditions (T*b)_i=0 for every
row i>=rank(A). Install one independent coordinate for every nonpivot
column and reconstruct every pivot column. None of the older free
coordinates may be zeroed. The final stage alone may stop after the
complete cokernel equations, since they are equivalent to existence of
the entire final-level affine response. This is an existential
projection and should be described that way in the artifact metadata.

The expected kernel is floor(L/2)+5 for L>=3 and c!=0, with the
characteristic-zero proof for L>=5 in X27 P2. Levels 3 and 4 should be
checked directly against M19. The helper asserts this formula so that
a wrong parity or symbol term cannot silently remove parameters.

### Dimension accounting reconciled

The six level-two parameters plus top kernels 6,7,7,8 at levels 3..6
give 34 parameters before genuine conditions. The genuine invariant
counts at levels 4,5,6 are 0,2,2. Root's exact-Q generic stage-six chart
eliminates all four equations with nonzero constant pivots, leaving
24 coordinates at a fixed complete second jet. Adding its six low
coordinates gives 30 at fixed c=C0; adding c gives 31. This is exactly
M19's convention: `swarm/M19/zcount.py` line79 explicitly sets
`dim3 = 1 + k2 + Nk.shape[1]`, where the leading 1 counts c0, and
`swarm/M19/theorem.md` C1 describes c0 as a parameter. Thus there is no
dimension discrepancy. Independence/regularity on special low strata
still requires its own calculation.

## What to reuse from X29

The safe reusable pieces are:

1. `parametric_model.py:tracked_eliminate`: solve an equation for one
   unprotected variable only when its coefficient is a nonzero scalar
   times a monomial in explicitly inverted units. Preserve each pivot
   record, its inverse and the reconstructed coefficient expressions.
2. `model.py:span_reduce`: constant-field linear row-span reduction.
   This preserves the polynomial ideal. Every actual denominator must
   be checked at the selected modular prime.
3. `restart_compact.py:compact_context`: remove a ring variable only
   when absent from **every** reconstructed coefficient and equation,
   and retain protected low parameters and unit coordinates. Reintroduce
   all future-level symbol coordinates before their stage. This is a
   representation change, not fixing them to zero.
4. Its checkpoint/restart pattern: compressed bounded shards of exact
   X, equations, names, guards, pivot records and constructor arguments.
5. `compact_model.py`: exact specialization by adjoining the true fiber
   equation, followed by reversible affine elimination. A generic
   parameter line is not specialized by simply deleting its variable.

X29's `restart_projected.py` precombines bilinear terms by the symbol
row transform before polynomial evaluation. MHS is not bilinear because
of profile composition, so that exact implementation cannot be copied
unchanged. Equivalent preprojection is possible for a circuit or sparse
assembly, but its full finite-stage rows must first be validated.

## Guard and stratum bookkeeping

Use normalized strain t from X27 P1, not sym Du. At a real symmetry-line
point its matrix is [[0,t,0],[t,0,0],[0,0,0]]. The rank-two invariant is
W=e_z.(grad F cross grad G)=2*delta*G_y. Thus delta!=0 is necessary,
but it is not sufficient: either retain W as a polynomial guard with
sat*W-1=0 or prove W is nonzero on the chosen exact fiber. Do not
replace W by a freely chosen constant unless that defines an expressly
smaller third-jet fiber.

Separate beta=delta+1=0 from beta!=0. It is not excluded by rank two,
and its stream-transfer rank drops. The exact beta0 Z6 example supplied
by X27 is a mandatory validation case. Likewise t=0 must be permitted
in a separate model; a unit ideal there would be a warning because
symmetric germs are expected. Do not use a squared strain norm as an
algebraically closed-field guard: isotropic nonzero tensors may have
zero squared norm. The scalar t itself is the correct chart coordinate.

For fixed rational c, verify all constant symbol denominators modulo
each prime. A symbolic c chart may add exceptional loci c=0 and
1+c^2=0 over complex/finite fields. It should not silently divide them
away. Symbolic second-jet parameters do not change the top symbol;
therefore one-at-a-time parameter lines can retain fixed c and avoid
that additional complication.

## Validation and cluster handoff

First compare all polynomial rows against M19 at random invariant jets
modulo two primes. Compare E1*,Q* to F times M19's original series,
including the rows that parity makes zero and all syzygy rows. Then
compare the analytic top symbol against exact finite differences of
M19 for levels 3,4 and representative higher levels. Reconstruct the
beta0 Z6 certificate and demand exact rational zero in every original
row; its given grad F, grad G and normalized strain must also match.

Each stage export should state: c and the fixed/free six second-jet
coordinates; all guard equations; original row/column counts; symbol
rank and free-coordinate count; coefficient field; eliminated variable
records; stage index; and whether the final response was projected.
Record source hashes before solver invocation. Serialize fully expanded
polynomials, reduce every modular coefficient to [0,p), and reparse
the actual solver input to compare it to the source polynomial list.
Never infer solver completion from a zero driver exit alone.

The cluster package should contain a generator runnable from a clean
checkout and print EXPORTED followed by each complete input pathname.
Keep repository artifacts below 2 MB apiece by chunking large inputs;
include exact chunk ordering, length and SHA256, plus a bounded-memory
reassembly command. Give an explicit command for each of two primes
and every parameter line, and document all additional localization.
README outcomes must distinguish unit ideal, nonunit completed basis,
solver timeout/crash, and real/characteristic-zero conclusions.

## Characteristic-zero certificate route

Two modular unit ideals are finite-field evidence only. After finding a
small fixed slice, use a modular Singular lift or equivalent to acquire
finite Bezout multiplier supports. Construct the rational coefficient
matrix A of all supported monomial*f_i products, with constant target
b. Fix one square nonzero minor modulo a good prime. Recover a
**normalized complete** rational left kernel using that same fixed
minor at all primes. Verify L*A=0 and L*b=0 exactly over Q, with the
identity normalization proving independence. Together with the modular
minor rank lower bound, this proves b lies in Col_Q A and hence 1 in
the rational ideal. The X29 dual method is reusable without constructing
large primal rational multipliers.

Before making a finite-jet theorem, audit the entire map from the
original fixed second jet to this rational source ideal: every pivot
must be a nonzero rational or listed unit on that fiber, the source
must retain all higher coefficients existentially, and the certificate
must hash the precise supplied equations. A rational unit certificate
on a further W=w fiber excludes only that third-jet fiber.

## Saved-export solver and explicit guard selection

`solve_export.py` postprocesses `mhs_model.py` metadata plus literal
`.ms.partN` input and optional `.jetN.json.gz` reconstructed coefficients.
It computes W by independently differentiating the saved low magnetic
field and checks

    W = 4*delta*(alpha*(2*delta+1)+Bz_yz_coefficient).

The latter check is over the source coefficient field: modular integer
representatives need not satisfy the normal-form identity literally
over Q. It reconstructs normalized t from the saved low field, pressure
and profile coefficients, rather than using placeholder parameter values.

Use `--saturate rank` (or the flag alone) for W!=0; explicitly use
`--saturate rank,strain` for W*t!=0. The zero-strain control is therefore
never removed implicitly. A single fresh inverse variable imposes the
product inverse equation. W already contains delta, so a separate delta
inverse is unnecessary. No numerical value of W is fixed. For the free-r
line (c,alpha,delta,d,c1,q)=(1,2,1,1,2,3), t=(7-r)/2 as requested.

`--prime` may reduce a rational source or retain its modular
characteristic; it cannot change an already modular source to another
prime. Every emitted polynomial is expanded and coefficients are
canonical residues before reaching msolve. The literal emitted input is
reparsed and checked against the intended polynomials. Source, prepared
input and solver output hashes are saved. Free low coordinates absent
from the ideal are preserved as projection coordinates.

`--export-only` creates a cluster-ready manifest and input chunks, prints
each `EXPORTED` path, and makes no solver decision. Otherwise the script
runs msolve with six threads and the inherited sw affinity/memory limits,
with `--timeout` (default 60 seconds). Input, answer and diagnostics use
anonymous seekable descriptors, then are saved in chunks below 1.4 MB.
All persistent output remains within X32. A unit result requires return
code zero, a complete expected output format with the matching field,
and the literal leading basis `[1]`. Timeouts, native failures and
unexpected outputs have explicit nondecision statuses.

## Optional early Groebner reduction

`solve_export.py --groebner 2` now requests full reduced coefficients;
the default `--groebner 1` still requests the leading ideal. The direct
runner accepts `run_solver(..., groebner=2)`. A completed nonunit full
basis has a separate status from a leading basis.

`groebner_model.py` subclasses `ReducedModel` and, by default, invokes
bounded modular msolve after each stage starting at seven. The child
budget is explicitly 30 or 60 seconds. It saves the raw source model,
canonical input, solver answer and status before any algebraic replacement.
It accepts only completed coefficient output in the correct field and
exact supplied variable order, then independently reduces every old
generator by the supplied basis. Failure or timeout leaves the original
model unchanged. It also attempts the opposite inclusion by direct
division of every new generator by the old generators. When both division
checks vanish, ideal equality is independently certified over F_p.
Otherwise reverse inclusion is explicitly attributed to trusted exact
msolve output and the result remains an exact modular CLAIM.

On an accepted basis it reduces reconstructed jet coefficients modulo
the retained equation ideal, performs only constant affine eliminations,
and compacts the polynomial context. It introduces no new guard and fixes
no jet or profile coefficient. `--reduction-seconds` bounds the checking
and reduction pass; a failed pass does not replace the model. This is an
optional representation strategy, not an assertion that stage twelve
becomes tractable. The helper was supplied without launching a run; root
schedules its smoke tests and any production computations.

## Negative result: shifted-unit substitution growth

Root independently proved the beta0_sub W=2/3 real boundary exclusion
with the original Phi equations (`beta0_sub_boundary.md` and
`beta0_sub_certificate.py`). `shift_rank_model.py` implements the
resulting W*(W-2/3)!=0 chart with explicit inverse variables and exact
unit-factor certificates. Root's exact-Q stage-six smoke passed after
converting FLINT integer denominator exponents to ordinary integers for
JSON serialization. The affine W-2/3 pivot correctly eliminates k3v1
at stage five without fixing W or any other physical coefficient.

The modular production experiment at 32003 nevertheless showed a major
representation failure. Stage eight completed in about 2.50 seconds
with 7 retained equations, 19 active coordinates, 5,040 equation terms,
168,882 reconstructed-jet terms and maximum equation degree 15. Stage
nine then needed about 165 seconds and expanded to 20 equations,
22 active coordinates, 833,543 equation terms, 7,026,593 jet terms and
maximum degree 34. Arithmetic completed, but the large JSON checkpoint
raised MemoryError. Its solver input and metadata had already been
written; root is responsible for repairing the coverage metadata whose
post-export wrapper had not yet run. This is a computational growth
result, not an algebraic emptiness or existence conclusion.

A read-only audit of the saved stage-eight pivot history found every
accepted coefficient was a constant or an affine polynomial in W with
at most two terms; all inverse-denominator clearing powers were zero.
Thus those records do not support attributing the slowdown primarily
to complicated coefficient factorization. The accepted stage-eight
substitution right sides already had 687, 979 and 796 terms. Global
composition of those expressions into all older coefficients, followed
by nonlinear series products and shifted-unit normal forms, is the
concrete source of substantial expression growth. No profiler was run,
so the relative CPU costs are not independently isolated.

Skipping large affine substitutions while retaining their equations
would preserve every component, but would also retain more variables;
a coefficient-only term cap would not prevent the observed large-right-
side substitutions. No further subclass or retry was made. Root chose
the raw generic resume and larger cluster solves as the next path. The
shifted localization remains a valid chart and real-coverage reduction;
it was not an effective local size reduction in this production run.
