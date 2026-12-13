STATUS 02:33 | now: complete (Tp) CLAIM in result.md | since last: all eight checks and evidence links verified | next: independent review
# X153 work log
Started 00:27 EST on Dec 13. Deadline 05:27 EST. Use
`SW_MEM_GB=2 PYTHONDONTWRITEBYTECODE=1 swarm/sw run X153` from root.
No inbox at launch. Branch inspected read-only before learning the lane rule,
then only swarm commands. No computations or requests outstanding.

Goal from [BRIEF](BRIEF.md) is a uniform transcendence exclusion for fixed profiles through
level six on X28's branch. I use X151's p=P, T, x=-nu sigma, n=nu.
[Theorem A](../X151/algebraicity.md) addresses T algebraic over k.
[Handoff](../X151/projective.md) concerns k,p,T independent.
My initial approach is to take a place over generic k with G=p^2+T^2 unbounded.
A uniform exclusion would force G algebraic over k, leaving an angular equation
as in [Theorem G](../X151/cone_algebraicity.md). The reason to try valuations
before Jacobian minors is the disappearance of profiles on many principal faces.
Transverse derivatives at a generic divisor must be controlled, as Q5 warns.

## 00:50 — Large tilt

Inbox checked. [Lemma H](horizon.md) bounds the closure by dimension two
when G has a pole over generic curvature and tilt dominates p, T and
velocities. All constants complex through level four. It covers the
outstanding x chart of [X151's handoff](../X151/projective.md),
even allowing cancellation at the norm pole. Evidence is a written
argument and [exact checks](verify_horizon.txt), internally checked.
The geometric step is to include the entire curvature axis at infinity,
then intersect by the invariant hyperplane of inverse curvature zero.
The six-dimensional space of formal modes of the resulting field can
be classified using homogeneous coefficients. No assumption on
the derivative on a residue field is needed. The first direct rational
basis for the nonisotropic face timed out at 45s, replaced by D=Yd and
a monic W² reduction, then the B²,BW subring. The first invariance check
missed the +a in passing from normalized to unscaled jets, corrected.

Proof files so far are compact.py, horizon.py, hseries.py, testhor.py,
noniso.py, verify_horizon.py and verify_horizon.txt, plus horizon.md.
Reproduce via
`SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_horizon.py`.
Preliminary files including the R_*.txt dumps explored z=n/(k² x)=1
reached by forward normalized flow toward k=0. That route needed estimates
and large rational Taylor polynomials. It left isotropic tangent directions
even on the zero-inverse-norm section. Superseded by the smaller
horizon system. A bulk cleanup command was denied by the workspace.
Exploratory files remain, outside the proof. No pending jobs or runs.

Next, along (H1) and (H2) at ell=0, test normal variations. The
constraint c²=ell y(u²+v²) makes c small relative to the larger of
norm and position deviations on H1. H2 may split into d=0 and d nonzero.
For other generic-k norm poles, classify principal directions,
including stationary projective points, and exclude them via their
variational constraints. If G is algebraic over k, Q2 solves for angular
velocity. Try to generalize X151 Theorem G by studying the leading
coefficients at a pole of p over generic k.

## 01:08 — No lifts at large tilt

Read 00:59 inbox, noted related curvature pole checks, no spatial
checks needed. [Lemma L](lifts.md), written argument and
[exact arithmetic](verify_lifts.txt), internally checked, excludes the
large tilt place of Lemma H uniformly. This settles the open tilt
case in X151/projective.md. The key last exceptional branch d=-3/4
was handled by following y=k²/G to the other fixed point y=16 of
the boundary flow. There the sole invariant boundary curve would
force a regular function of negative weight, impossible.
Reproduce via
`SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_lifts.py`.
Proof dependencies in addition to Lemma H are hnormal.py, h2odd.py,
h2filter.py, odd_check.py, edge_series.py. All other h2*, edge_all*,
hnlinear*, quad* and row4* are intermediate explorations. An attempt
to factor the symbolic mixed correction in Sympy was stopped by me,
replaced by FLINT in the exploratory odd_check. The correction could
depend on a profile constant, hence switching to y=16. The first terms
of C42,C43,Q4 at this lift cancel against the norm relation.
No runs or cluster jobs pending.

Next, classify the remaining principal directions. Aim to use
only derivatives of the quartic at principal order, testing a
homogeneous degree bound in X151's style. For projectively fixed
points with changing k take the closure to either k=0 or k=infinity,
use the new singular-point method. If necessary vertical exceptional
directions in X151/projective.md will need separate tests with
isotropic T/p. If G is algebraic try to simplify Q2 and prove that
p,T are algebraic as well.

## 01:35 — Proposition P

Checked inbox through 01:10 warning on Singular, no sat used here.
[Proposition P](directions.md) is now written with
[exact checks](verify_directions.txt), internally checked. Reproduce by
`SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_directions.py`.
Relies on directions.py, angular.py, isopoint.py, tpole.py and
X151 principal_rows.txt, principal_check.py in addition to the
earlier checks, both rerun after generalizing compact and horizon
to the p chart. No subagents. No pending cluster jobs or runs.
The quartic alone gives the homogeneous degree bound even in
isotropic directions. Isolated T dominance needs a second comparison
with four terms, see the proof. In particular k,p,T are algebraically
dependent. At a transcendental G=p²+T², every place over generic k
with G unbounded must have p unbounded and
(X,T,alpha,beta,D beta/p)/p -> (0,-j,0,2j,-4j), j²=-1,
and the orbit closure is a surface. If G is algebraic, the bound is
not yet known here. Next try signed leading equations of C,M,N
from X151/pole7.py to settle that case.

### The remaining pole of G (exploratory)

At p=1 normalize by p and use the generalized Horizon('u').extend().
The question is whether the surface can contain the k-axis at (P).
At k approaching zero, write y=k², z=-j n c/y, x_new=x+z, m=1/G,
v_new=jv-1, b_new=-jb-2(1+z), s_new=-js+4(1+z)². At y=0 there is
a full family of fixed points with z,m arbitrary and all other
coordinates zero. center.py, center_series.py and resonance.py
explore the Taylor equations up to y². Their eigenvalues are
integer multiples of delta y/y, and the resonances through order
two appear to be compatible after the norm equation. An alternative
formal justification is Puiseux series in m over algebraic functions
of y (P gives dimension 2). In the coefficient equation
(2y d/dy-L(0))f_n = lower, the right side is polynomial in y by
induction, all eigenvalues of L(0) are 0,2,4, so f_n must be
polynomial too, logs ruled out. One can reexpand at y=0.

Main intended route for (P) uses k approaching infinity. Take
ell=k^-2, Y=k²/G, w=Pi c Y/(n ell) as in Lemma H. At ell=0 and p
normalization, the new point is x=a=Y=w=0, jv=1, -jb=2,-js=-4.
iso_end.py, end_fast.py, end_basis.py explore the invariant section
using full series as in Lemma H, with weights 1,1,1,2,2,2,3, no
resonance defects. n_face.py and n_end.py lift X151's N from
pole7.py via signed jets to this section. n_form.txt regenerated via
`SW_MEM_GB=2 swarm/sw run X153 swarm/X153/n_end.py 10`.
end_basis.py 10 0 1 2 3 4 5 gives exact bases for X=0 or Y=0;
end_basis.py 10 65521 6 7 gives [1] when XY nonzero, one prime
only, not evidence yet. Find a smaller exact basis by removing
the h terms and using the R4 pivot for Yd. end_ideal.py was stopped
by timeout at 45s, end_series.py interrupted and superseded by
end_fast.py, h1_generic.py stopped and superseded by isopoint.py.

The section for x=0 is interesting. At y=Y, t=jv, r=-jb-2t
(unshifted normalized variables), a=-y/4, the main angular graph
is 16r²=(3y²+16y+32)t²-2(y+4)²,
-js=(y/4-2)(-jb)-t(y²/16+y), verified by ang_verify.py.
Here delta y=(2+y/2)y, delta t=(r+2t)(t²-1). For an algebraic curve
with y,t nonconstant, at y=-4, t cannot have a pole by the cubic
growth and must tend to 0 (at ±1 eigenvalue is positive, wrong
sign). At this point r=t=0, x=0, a=1 is the fast curvature pole of
X151/affine.md. On the curve t has order half that of y+4 by
the displayed r² and first variation eigenvalues -1,-3 for t,r.
In this case Pi=0 by g=1-t² nonzero and thus w=0. For the whole
surface at this fast equilibrium, c is an ordinary coordinate
function and ell=c²/(y g). All eigenvalues are negative integers
-1,-1,-1,-2,-3,-4 with semisimple -1. The completed local ring
of an invariant branch is graded by generalized weights (project
onto generalized eigenspaces modulo powers of maximal ideal).
It is the completion of a finitely generated weighted algebra of
dimension 2. On a branch containing the boundary curve, degree-one
parts of c,t are independent, since c multiplicative, vanishes
on the curve, and t has nonzero degree-one restriction. Hence the
nilpotent part of delta vanishes by separability over the two
weight-one coordinates. This rules out logarithms and X151 affine
fast calculation requires T(0) fixed by profiles, contradicting
independence. fast_log*.py explore why logs must be controlled.
Still need exclude Y=0 angular boundary curves and t=1 curves at
Y nonzero. The latter reach y=-4 with -jb=1 or 3, or an exceptional
t=1 solution with B=-1/2 in end_basis.py. Need address w-axis
since R only sees x³w, possibly compactify with x³w instead.
Do not forget other charts and proofs in the earlier sections.

## 01:49 — Proposition G

Inbox checked through 01:37. No paths in txt logs. No pending runs or cluster jobs.
[Proposition G](G_algebraic.md) (CLAIM, exact internal checks) settles
the algebraic-G case, using X151's Theorem A only for algebraic p.
Reproduce from root via
`SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_G.py`.
[Transcript](verify_G.txt), [signed polynomials](Gscaled.txt).
Dependencies signed_top.py, Gscaled.py, n_face.py, iso_end.py,
end_fast.py plus Lemma H dependencies and X151/pole7.py.
Gboundary.txt has supplemental output of Gboundary.py.
Other G*.py are explorations, incorporated in verify_G.py.
The independent tilt would contradict the X^6 term of the quartic.
With X algebraic over k,p, taking all p-poles finds the only possible
norm G=H−k²/4. Then X has no poles over generic k, impossible.
This proves dim at most two uniformly, without higher rows.

Only remaining case for the question is the surface of (P) with G
transcendental. X151 Theorem L in the inbox makes this our priority.
Try restricting admissible rates of growth of X,G as functions of p
over generic k *first*, by the Puiseux recurrence as in Proposition G.
Could reduce the possible boundary curves at k=infinity. Alternatively
classify all divisors with X-poles to prove X is bounded on generic
fibre. See earlier exploratory notes for approach via the fast point.

## 02:11 — All outstanding cases now have exact internal tests

Inbox read through 02:08. No runs or cluster jobs pending. The full
argument is being written. I found both y=0 exclusions before seeing
X151/angular_lift.md today, using a different approach to the conic
and the same normal determinant for the extra curve as X151 Lemma O.
Theorem A (p and G algebraic implies all algebraic), X151 polar
flow and principal checks, X151/pole7.py signed and unscaled rows,
infty_series.py jet engine, and X87 exporter are the dependencies.
My argument for fast surfaces builds on X151 Theorem I and has to
allow logarithms. No dependence on Theorem L or X151's new angular
lemmas in the algebraicity proof.

At (P) use the ell=0 section, adjoining W=x^3 K as in end2.py.
The field stays polynomial, W determined by one equation. Hence no
spurious W-axis. In (P) series W has slot 6, solved by R6.
P_ideal.py computes 10 terms after imposing N from n_end.py.
P_reduce.py replaces d by D=d X^2 Y (V=0) or D=d X Y (V nonzero,
W zero, h solved by R6). The direct nonhomogeneous GB hit timeout
45s. P_hom.py certifies (XY)^7 for the first homogeneous sector
over Q (P_hom1q.txt). On sector 2 direct homogeneous and successively
saturated reductions were too slow (210,150s). P_matrix.py 10 2 15 1
certifies X^13 Y^2 belongs to that sector via a 1748x1748 rational
solve and exact check on all 1956 coefficients, in ~21s (P_exact2.txt).
This excludes XY nonzero. For X nonzero Y=0, only the known H1
curve remains, excluded by Lemma L. For X=0 there are the angular
graph of ang_verify.py, three t=1 branches in (5) of Proposition G
and an extra W nonzero curve X=Y=B=0,V=A=1, excluded by the normal
rank (P_extra.py). The Y=0 conic reaches t=i where the surface must
have a positive mode since delta Y/Y=2. There is only one positive
branch, in the angular graph with Y varying. The t=1 branches reach
Y=-4 with B=1,2,3. Each needs a positive branch because t-1 has
positive log derivative. verify_unstable.py classifies these: B=2
impossible, B=1,3 reach t=0 on B=t,3t with Y=-4. All angular
curves with Y and t varying reach Y=-4,t=0 by local growth. All
these approaches are excluded by [Lemma F](fast.md), with graded
logarithms and an exact quadratic comparison N7 and M8.

For the positive-branch argument, lift generalized eigenvectors
compatibly on completed local Artinian quotients and kill generators
of nonpositive real weight. The quotient has positive dimension:
otherwise monomials in positive generators of bounded total degree
span it, so times arbitrary nonpositive generators they span every
finite quotient. But powers of a function with strictly positive
logarithmic derivative at the point give unbounded positive
eigenvalues on first nonzero maximal-ideal graded parts. The quotient
kills ell. Thus obtain an invariant branch in the algebraic ell=0
section with positive leading eigenvalue.

## 02:20 — Complete written CLAIM

Inbox checked through 02:08. Start at [theorem.md](theorem.md),
the full statement, proof map and dependency list. All seven
checks there have run successfully. No active runs or pending jobs.
[boundary.md](boundary.md) now gives Proposition S. P_matrix.py
verifies *both* mixed-sector identities in verify_P.py and multiplies
the recovered polynomial multipliers back into the input equations.
verify_unstable.py includes the conic and the t=1 cases, followed by
verify_fast.py. I added the direct proof for p,T algebraic in
G_algebraic.md, checked in verify_G.py. It removes the dependence
on Theorem A. Also verify_directions.py now derives the stationary
N tests directly in raw_fixed.py, with the principal families
checked on the quartic here, removing the cached principal_rows.txt
dependency. Key inputs from X151 are the polar and signed reductions,
Laurent engine, projective families and strategy. No reliance on
their new angular lemmas or on Theorem L for algebraicity.

## 02:31 — Verification and audit

Inbox read through 02:08. The seven drivers in the previous version
of theorem.md passed in sequence. I checked additional details and
reran the affected scripts. In verify_directions.py the earlier matrix
column test for the second section at u=-1/2 set V=0 instead of U=V.
The printed kernel already gave the claimed dimension. The driver now
checks U=V and both eigenvectors directly, and angular.py checks the
curvature independence and fixed-point eigenvectors. verify_G.py now
checks both angular substitutions in the raw Q2 equation, including the
degenerate coefficient A=0. verify_fast.py derives the indicial matrix
with a symbolic exponent and checks the variables in the remainders.
The proof text gives the matrix and the precise graded field argument.
All these stronger checks passed. No sat operation used.

I also added [verify_rows.py](verify_rows.py) and its
[transcript](verify_rows.txt), comparing X87/X151 with Q5 on the full
Laurent jet ring. All six rows through level five agree coefficient
by coefficient. Substitution into uneliminated Q2,C32,Q3 also checks
the polar elimination. No remaining runs or cluster requests.
Everything here is still internal, including this input cross-check.

## 02:33 — Final handoff

Inbox checked through 02:08. [result.md](result.md) gives the answer,
scope, evidence, failed routes and proposed referee checks.
[theorem.md](theorem.md) is the proof entry point. All eight
verification transcripts end in success. Checked the referenced
local files and size limits. No unfinished runs, pending requests,
or exceptional real cases left in the assigned question.
