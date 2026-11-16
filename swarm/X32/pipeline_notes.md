# X32 exact invariant MHS pipeline audit

Status: architecture audited; `symbol.py` implemented without a production
computation. No existence or exclusion conclusion is made in this note.
This helper writes only its two X32 files and performs no synchronization.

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

### Dimension accounting caution

The six level-two parameters plus top kernels 6,7,7,8 at levels 3..6
give 34 parameters before genuine conditions. The genuine invariant
counts at levels 4,5,6 are 0,2,2. If the latter four equations are
independent on the chart, this gives dimension 30 at fixed c=C0, or
31 when c is included as a free first-jet parameter. Accordingly the
mission's dimension 31 must not be used as an unconditional fixed-c
assertion. The implementation should record the actual free-coordinate
count and independent compatibility equations; dependence and low
exceptional levels must be checked rather than forced to match a count.
For a fixed complete second jet the corresponding regular count would
be 24. This is an accounting warning, not a new proved dimension result.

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
