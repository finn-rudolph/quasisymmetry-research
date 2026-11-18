Last updated 2026-11-18 18:09 by the orchestrator (Claude Opus 5.5)

# Panel dossier: the finite statement (AX), parts (i) and (ii-a)

You are one of three independent advisers (different models) asked the same question. You do not see the others'
answers. Read this dossier; you may read files of the repository (/home/d92/Code/mhd, branch `swarm`) to check facts,
but do not run heavy computations and do not modify anything except your answer file.

## 1. Where this sits

Goal of the project: an exact magnetohydrostatic equilibrium on a solid torus that is quasisymmetric (Boozer sense),
has nested toroidal flux surfaces, |B| not constant on them and no continuous Euclidean symmetry, or a proof that none
exists (`PROBLEM_STATEMENT.md`). One branch is nearly closed: **a stellarator-symmetric vacuum QS field with nested
tori about an elliptic magnetic axis does not exist, provided one pointwise finite statement (AX) holds** (implication
proved in outline: `swarm/M27/theorem.md` Lemma F + Theorem A; `swarm/M26/stellarator_vacuum.tex`). The axis crosses
the symmetry line at a point; there a regular singular point of the line ODE system has universal indicial exponents
(Lemma F), and (AX) supplies the starting values. Words used below (jet, level, stage, normal form, strain, witness
u): `reports/guide.tex` Sec. 5-6 and its glossary (App. A).

## 2. The statement (guide Statement 6.1; `swarm/M27/theorem.md` Sec. 3)

Let (chi, u) be a real invariant stage-10 jet in normal form at a point of the symmetry line whose second jet is
(a, h, k, r, t) = (0, h, 1, h - g/2, 2s - h + g/2), g != 0 (axis-type point: u(0) || B(0), W(0) = 2g != 0,
Hess psi(0) = diag(2h - 2s - g/2, -g/2, 0)). Then **(i)** s = 0; **(ii-a)** u_0''(0) = 0; **(ii-b)** s'(0) = 0 and
u_0'''(0) = 0. Here s(x) is the strain function and u_0(x) the restriction of u to the line (Taylor coefficients as far
as the jet determines them). Parameters (h, g, s) = (h0, g0, s0); in (i) s is the parameter (strain at the point).

## 3. Sizes

Stage 10: 3 parameters, 48 unknowns (kernel coordinates of levels 3-10), 40 equations (2+2+6+6+12+12, levels 5-10);
level-10 coordinates occur in no equation, level-9 ones only linearly, and so on (overdetermined only in the low levels
after elimination). After linear (fraction-free) elimination and the chi-only form: (i) 9 variables including the 3
parameters (generator `swarm/M25/par_pt.py`; M27's `ax9_post.py --s0 sym`); (ii-a) 25 conditions of degree <= 30 and
up to 23198 terms in 8 unknowns (a2..a6, s1, nr2, nr3) and 2 parameters, guards g0, h0, 8h0 + g0 (`swarm/M27/ax9_post.py`);
(ii-b) 11 conditions (<= 535 terms) in 4 unknowns and 2 parameters. A second engine: `qslib/engines/axis.py` (from
`swarm/M35/ax1.py`, also does pressure), cross-checked against M31's `qexp.py` and Cartesian residuals.

## 4. What is known (status words: `rules/COMMON.md`)

- (ii-b): exact over Q for all complex (h0, g0) with g0 (16 h0 + g0) != 0 (M31, certificates, two checkers); mod p for
  all (h0, g0). Structure: after linear elimination one unknown is left and divides every condition; at (h, g) = (1, 6)
  the stage-10 ideal is exactly the linear ideal of the symmetric jets (reduced, isolated). On the line 16 h0 + g0 = 0
  the last step (s1 = 0) is open over Q (a Q(h0) lift in one variable order gave a target of degree 427, not a power of
  h0; further orders are running).
- (ii-a): stage 10 on 79 random rational slices: exactly the linear ideal of the symmetric jets (mod p and char 0);
  stage 9 has the symmetric component plus 338 isolated non-symmetric points. Guard locus 8 h0 + g0 = 0: decided mod
  two primes (targets nr2, nr3, ni2). h0 = 0: decided at stage 9 on slices; symbolic run open.
- (i): stage 10 `[1]` at 150 random rational slices (mod p and char 0); stage 9 is 5 equations in 5 unknowns
  (s'(x0), U(x0), U'(x0), the data of Lemma F), zero-dimensional of degree 536 at generic slices (535 on h0 = s0,
  lower on 4h0 + 5g0 = 0, g0 = 2h0, 2h0 + s0 = 0), with 55 real points at (1, 6, 1). One exact point over Q.
- Mechanism (M32, proved implication; `swarm/M32/theorem.md`): the first-order translate of a stage-(L+1) jet along the
  axis is a tangent vector of the scheme of stage-L jets ("re-centring"). On the stage-9 invariant variety the stage-10
  conditions read M(e) r(e) = 0, M a square matrix of the odd equations against the odd directions (6x6 or 7x7),
  invertible at the invariant jets, r the re-centring vector whose (P + u11)-component is g s. So stage-10 jets lie
  over {det M = 0}; "det M != 0 on the stage-9 variety" gives (i) (checked mod p on 10 slices, 20-25 s each). The
  image of {det M = 0} in parameter space was not computed (estimated degree about 536 x 34 in s on a line).
- Geometry (M37 Lemma H): at an axis point the second jet is (W, d; z, z') in R^2 x T H^2 with z = (P + s1) +
  i (T - tau); along an axis it is the tangent lift of a curve in the hyperbolic plane; the strain is half the
  hyperbolic velocity; symmetric type = {Re z = 0, Im z' = 0}. (`swarm/M37/result.md`, `theorem.md`.)
- Each level is linear in its own unknowns; the conditions are linear in the strain ("strain form", M21).

## 5. What failed (exact Gröbner runs, msolve 0.11, F4 with pair cap 2000, 32 cores, 380 GB)

- (i) with (h0, g0, s0) symbolic (M25's AX, 9 variables): no answer in 24 h; still in F4 degree 21 with matrices
  about 1.07e6 x 3.66e6, about 2 h per step. M27's AXP1 (same statement, other variables): no answer in 24 h.
- (ii-a) with (h0, g0) symbolic (AXP2): targets nr2, s1v, nr3 each without answer in 7.8 h. Guard locus h0 = 0 (one
  parameter): no answer in 7.8 h per target. Locus s0 = -2h0 of (i) (two parameters): no answer in 22 h.
- Locally (3 GB) any two-parameter run at stage 10 exceeds memory within minutes. Exact Q lifts (Singular `lift`) of
  whole systems time out; CRT reconstruction of multipliers did not converge.
(48 h reruns of several of these are queued; nobody expects much from them.)

## 6. What worked before (`KNOWLEDGE.md`, entries K6, K7, K18, K19, K23)

Structure first (Lemma F turned four-parameter line statements into (AX)); linear fraction-free elimination with
constant pivots, parameter pivots only as saturated guards; going one stage higher (in four cases a statement failed
at isolated parameter values at the first deciding stage and held one stage higher, where runs were also cheaper);
appending decided targets as equations (one target: < 1 s instead of 6-10 h); a toric change of variables (75 s
instead of 34 min); a better variable order (1.8 h instead of > 11.5 h); a minimal generator subset (5 of 19) for exact
lifts; one-parameter lifts over Q(t) in several orders with a gcd of the targets. Also known: sampling (slices, F_p
statistics, Krull counts) cannot exclude extra components (K20); exceptional loci without real points are common (K8).

## 7. The question

Propose and rank (at most six) approaches that could do one of the following for parts (i) and (ii-a) of (AX):
(a) decide them for ALL parameters (mod p is a useful first goal, over Q or by hand the final one);
(b) give a formulation light enough for existing tools (msolve, Singular, python-flint, numerical algebraic
    geometry; a 1000-core cluster with up to 48 h and 1.5 TB per job is available);
(c) explain them structurally (why the strain vanishes where the axis crosses the symmetry line).
Different mathematical angles are welcome, including long shots (label them).

For each approach give: the idea; why it is plausible for THIS system (refer to the facts above); a concrete first
test of at most one hour with existing code; the most likely failure mode; what it would deliver if it works. Then
say which approaches you would NOT try, and why. Be concrete and critical; do not pad. At most three pages.
