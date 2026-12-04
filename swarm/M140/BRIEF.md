# M140: signed identities on the axis (R16 strategy, P2)

Brief by the brief writer (4 Dec). Problem from the user and the orchestrator: P2 of `rounds/R16/STRATEGY.md`, its
first step and its early test of failure. The early test the strategy proposed (a linear programme on X67's closed
axes) cannot fail; the brief writer's first test, below, shows why. This brief replaces it by a test inside the
level-5 set.

## The problem

Setting (definitions: `statements/N_closed_axis.md`; M126 Prop. 7.1). Vacuum, W != 0 and Q != 0 on the axis.
M126's level-<=4 flow X [7f4c1a9f] on (K, g, Q, Q', J) and conjugates, with seven lower constants; D = X on
functions. The fixed-w_0 frame quotient is a smooth sevenfold with X64's coordinates (t = 1/k, a, c, d, u, v, j)
[6ef55225]; spatial dilation normalises w_0. Real data: b = conj(a), d = conj(c), v = conj(u), t > 0. Here
k = K Kb, and (L2) gives D log k = a + b - 2(c + d). Phi = (w_0, Xi_4, M, L) are the level-5 first integrals
[d5aef20e]: on the guard Da Db != 0, an X-orbit solves levels <= 5 iff Phi is constant along it. {D Phi = 0} is cut
out by four functions G = (D Xi_4, U, V, DL), and the ideal of D Phi, ..., D^q Phi equals that of
G, DG, ..., D^(q-1) G (`swarm/X75/orbit_closure.md`, "The equations defining the first-derivative locus"). On real
data V = conj(U), so each order of G is four real equations. Constant k on an arc gives Killing [90f798f4]; a closed
elliptic axis is never Killing (M126 Cor. 3.1).

**(SI) Signed identity.** Find V, rational in the state, invariant under frame rotation, polynomial in the
constants, with denominators that do not vanish on the real chart (powers of k and Q Qb, for example), q > 0 on the
real elliptic chart (h_F < 0), and multipliers b_ij, with

    D V = q (D k)^2 + sum_{i, j >= 0} b_ij D^j G_i .

On a closed real orbit of X in the chart along which Phi is constant, the integral of D V vanishes, so k is constant
and the orbit is Killing. The identity is polynomial in the constants, so it holds at all of them.

**(SI_w) Weak form.** On the real level-5 set, at every point with Dk = 0 the first nonvanishing D^m k has one sign
(k has no interior maximum, or no interior minimum). A closed orbit with k nonconstant has both, so again Killing.
This is pointwise and finite: with

    Z_J = {Dk = 0, G = DG = ... = D^(J-1) G = 0}  on the real guarded chart, constants free,

(SI_w) at order J says that D^2 k has one sign on the real points of Z_J off the Killing locus (with higher
derivatives where D^2 k = 0), or that there are no such points. The second alternative is the strongest outcome:
then k has no critical point on a real non-Killing level-5 orbit at all. (G has denominators; a critical point of k
where Da Db = 0 needs the level-5 rows themselves, which hold there by continuity.)

## What is known

- **The flow and the first integrals.** [7f4c1a9f], [d5aef20e]; `swarm/X73/fibers.md`: the cubic recovery (Lemma 1),
  the compatibility lemma, and Theorem 2's state scaling, under which the highest parts of X, Xi_4, M, L are free of
  the lower constants.
- **What (R5) has left on this chart.** Algebraic orbits are Killing [c398917b], so a real counterexample to (N)
  here is a transcendental level-5 orbit, (T) [a6f912ca]. At generic constants there is none (CLAIM: X78's sections at
  two primes); the exceptional constants are not located, and that is where (T) is stuck. (SI) and (SI_w) are
  statements at all constants that do not need to locate them.
- **Earlier closed-axis identities.** M126's loop identities (S4.1) and (LM) [4e61c220] are integrals of D(...) over
  a closed axis at level 2, of the same shape as (SI) with remainders of no sign; they give (N) <=> h_F >= 0 and no
  more. Identities of order <= 2 in u give no sign [dbf359bd]; level 3 has no finite-order first integral at W != 0
  [7fe43306]. Nobody has searched with the level-5 first integrals.
- **Test objects.** X67's closed axes [4f93b5f8] are closed real orbits of the same X in the quotient (the N = 20
  example: kappa in [0.896, 1], Xi_4 in [60.0, 81.8]), but Xi_4 is nonconstant, so they are not even level-4
  orbits. P* [42a45e8c] has constant k. No real non-Killing orbit of level 4 or 5 is known.
- **Counts for (SI_w).** In the 14 real unknowns (seven quotient coordinates, seven lower constants) Z_J has expected
  dimension 14 - (4J + 1): 9, 5, 1 for J = 1, 2, 3, and is expected empty for J >= 4, except for the Killing locus
  (stationary points of X in the quotient), which lies in every Z_J. The same kind of stratification at a symmetry
  point (orders of stationarity of the slope a) is M136 [e4580e3d]; its top rung did not fit in 380 GB, and M136's
  open question 4 asks for it at a general point. At a critical point of k reality adds a sign, which M136 did not
  have.
- **Machinery.** X64's export (`swarm/X64/lane/r4_mod.py`, `universal_r4.py`); X73's series evaluation of Phi and its
  differentials mod p (`swarm/X73/brief/rank_test.py`); the level-4/5 rows `swarm/X73/brief/res_L45.json`; M136's
  exact row checker along orbits (`swarm/M136/review/indep_rows.py`, about a minute per point); a float level-<=4
  engine in the coordinates (k, p, c, d, m, n, J) (`swarm/X67/review/float_engine.py`); the brief writer's
  `brief/lp_vacuity.py`. The .venv has no SDP solver (scipy's HiGHS does LPs); ask the orchestrator if you need one.

## The brief writer's first test, and what it changes

The strategy's test: find multipliers a_i with the integral of sum a_i D(Phi_i) negative on every X67 axis; if that
is infeasible up to moderate degree, no identity of this shape exists. The prerequisite holds: X67's axes are
closed orbits of the same X in the quotient, with k and Xi_4 nonconstant. But the programme is feasible with a
single multiplier of degree one on the Xi_4 row. For the small-amplitude family, from X67's accepted linear data
(cosine mode v, odd amplitudes Bv/sigma, Xi_4 amplitude A_Xi):

    oint p D(Xi_4) ds = -t^2 (Bv)_p A_Xi pi/sigma + O(t^3),  (Bv)_p = -783/52,  A_Xi = -110912365/136448,

which is about -27190 t^2, of one sign for every N. On the N = 20 axis (t = 0.0177) the computed value is -7.32
(first order: -8.48); the other odd coordinates c, n, J give -2.26, -4.07, +0.95, with the predicted signs. And
a = -D(Xi_4) on the Xi_4 row works on every closed orbit along which Xi_4 is not constant. The axes exclude only
identities whose multipliers are all constants. Files: `brief/lp_vacuity.py`, `brief/lp_vacuity.txt`.

The reason is general. (SI) is a pointwise identity, so on orbits where Phi is not constant the multipliers absorb
anything. Only X-invariant sets inside the level-5 set can obstruct it. Heuristically (the duality for auxiliary
functions of Tobasco, Goluskin and Doering, 2018, on compact sets), an identity in the inequality form
D V >= q (Dk)^2 on the real level-5 set exists, up to approximation, iff no invariant measure carried by that set
gives (Dk)^2 positive weight: iff there is no real recurrent non-Killing level-5 motion. None is known. So a test of
failure has to look inside the level-5 set, where no test object is known; pointwise tests (SI_w) and measurements
of the identity's degree are what is cheap.

## What is wanted

1. **An early test of failure inside the level-5 set,** within your first hour and a half. One candidate is the
   weak form: real points of Z_J for J = 1, 2, 3 off the Killing locus, and the sign of D^2 k on them. Possible
   answers:
   - no real non-Killing points of Z_J for some J <= 3: then the target is a real emptiness certificate, uniform in
     the constants, and it would give (N) on this chart;
   - one sign of D^2 k: then (SI_w) at that order is the target;
   - both signs at J = 3: then (SI_w) has nothing below order 4, where the pointwise statement is (R5) at a critical
     point of k. That is M136's stratification moved to critical points: count it; do not start an elimination.
   You may choose another test if you see a sharper one. Say what it can detect.
2. **Then (SI) or (SI_w) at all constants,** or a negative with its exact scope: the shapes of q and V, the degrees,
   the tower order, and at which constants. Seeds with structure come first (lifting (S4.1) and (LM) to level 5;
   Theorem 2's weights); a blind certificate search in 14 variables is the wall in another form (M138, M136).
   If a linear or semidefinite programme is infeasible, its dual is a pseudo-invariant measure on the level-5 set:
   look at where it concentrates. A real non-Killing level-5 orbit would be the most interesting object this
   project could find.

**If it succeeds:** (N) for closed elliptic axes with W != 0 along which Q has no zero, at all constants, without
(T). A counterexample could then still live where W = 0 on the axis ((AX0) [67940337]), on axes on which Q vanishes
somewhere (X and X64's coordinates are singular at Q = 0, so the identity must be regular there, or that stratum
needs its own argument), and everywhere with pressure. Say which of these your result covers.

**If it fails:** a recorded negative. For (SI_w): no sign at critical points of k below the order where the pointwise
set is expected empty. For (SI): no identity of the tested shapes up to the stated degree; [dbf359bd]'s "reopen with
a multiplier search" then has an answer on the axis.

## Angle

P2 of `rounds/R16/STRATEGY.md`: identities that use closedness and reality, which no elimination over the algebraic
closure can use, and that are polynomial in the constants. Axis first; the second stage on flux tori is not part of
this lane.

## Setup

In the repository, with the cluster; Opus, effort xhigh; cores 8-11, 3 GB on the workstation (`swarm/sw run`); time
limit 4 h from the start time the orchestrator adds below.

Start: 4 Dec 08:35. Memory share while the brief writers M139/X80 and X81 run beside you: 3 GB.

## Reading

`rules/LANE.md`; `statements/N_closed_axis.md`; `swarm/X73/fibers.md`; `swarm/X75/orbit_closure.md` (the
first-derivative locus); the graph facts [7f4c1a9f], [d5aef20e], [90f798f4], [4e61c220], [a6f912ca],
[e4580e3d], [4f93b5f8] (`swarm/sw facts show <id>`); `rounds/R16/STRATEGY.md`, P2; this lane's
`brief/lp_vacuity.txt`.
