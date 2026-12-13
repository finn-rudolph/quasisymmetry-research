STATUS 00:50 | now: analyze two boundary families | since last: exact dim ≤2 in remaining X151 tilt chart, horizon.md | next: transverse equations at norm poles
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
