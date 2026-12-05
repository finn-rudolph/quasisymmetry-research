# X85: constant curvature with pressure (the pressure analogue of X73's constant-curvature theorem)

Brief by the brief writer (5 Dec). Problem agreed with the user: the pressure analogue of X73's constant-curvature
theorem (constant curvature, varying torsion). Sources: `swarm/M141/REVIEW.md`, Next steps 4 (open question 3);
`rounds/R16/STRATEGY.md`, P5 ("Pressure: structure before scale"), with its first step.

## The problem

**Setting.** X28's near-axis hierarchy with pressure and current (X28 Theorem B, on the phi-independent particular
beta branch), in M23's variables: arclength s, eta = B0 = 1, nu != 0 the helical on-axis transform per unit length,
P = kappa'/kappa - nu sigma, T = tau - I2 + nu/kappa^2 (`swarm/M23/theorem.md` Sec. 0-3 and 6; engine
`swarm/M23/engine_p.py`). X28 order n is level n + 1.
- Levels <= 4: the Riccati equation (K), Q2 (level 3), C3 and Q3 (level 4). Their constants: nu; b20, b11, b02, I2,
  pp (level 3); c30, c12, j2, I4 and c21 - c03 (level 4).
- Level 5 (X28 order 4): C42, C43, Q4, with seven new constants e40, e31, e22, e13, e04, j4, pp2.
- A germ is Killing iff its data are constant along s (a fixed point of the level-<=4 flow; the axis is a helix).

**Target (CC_p).** Every germ of levels <= 5 whose axis has constant curvature kappa = k0 != 0 on an arc is Killing.
This should hold at all constants, with no stellarator symmetry assumed, over C (complex data, as X73 did in vacuum)
and hence for real data. The torsion is arbitrary.

**The part that is done.** T constant (a helical axis) is closed (`swarm/M141/REVIEW.md`, verdicts 1, 2, 8,
ACCEPTED, exact):
- the non-Killing helical germs of levels <= 4 form a 3-dimensional family;
- none of them satisfies level 5, for any level-5 constants;
- hypotheses: only k0 nu != 0 and P non-constant; any T0, constants not assumed symmetric.

So the open case is **T non-constant**. On constant curvature, P constant forces T constant (by (K)), so P moves too.

**Second item (P5's first step): structure.** In vacuum, level 5 consists of rational first integrals of the
level-<=4 flow [d5aef20e]. Does the same hold with pressure? Concretely: the rank of the level-5 conditions in the
seven new constants, along orbits of the reduced level-<=4 flow, and whether levels <= 5 along an orbit amount to a
vector of first integrals being constant. This is wanted at least on the constant-curvature class, where (CC_p) uses
it. It is wanted in general if it fits; heavy symbolic steps go to the cluster.

## What is known

- **The vacuum theorem** [90f798f4] (`swarm/X73/constant_curvature.md`, `constant_curvature_certificate.py`; the
  referee's independent version `swarm/X73/review/cc_indep.py`). Its method has two steps.
  - Two level-4 equations make the torsion variable algebraic over C(x).
  - Every place over x = infinity is excluded, by face bookkeeping on weight intervals with arbitrary Puiseux
    denominators.
  - Most faces close at level 4. The bounded-ratio faces (X73's z0 = 0 and z0 = +-1, the second being one Frenet
    quadrupole o(x)) need level-5 rows, with leading coefficients free of the constants (e.g. 2880 i/k0).
- **The reduced pressure system at levels <= 4** (`swarm/M141/BRIEF.md`, "The problem" and the first test;
  `swarm/M141/brief/reduce_p.py`, polynomials in `brief/runs/reduced_p.txt`). On kappa != 0 and T != 0:
  - the state is y = (kappa, kappa', P, P', P'', T, T');
  - T'' = T2expr (from Q2);
  - C3hat = S P''' + Cb with S = (P^2 + T^2)/T;
  - one constraint Xi-hat = S Xi_b - Xi_a Cb (Q3 after eliminating P''').
  - No symmetry is assumed in these polynomials (b11 and c21 - c03 are present).
  - The reduction divides by T and by S.
- **Level-5 tools in this chart.**
  - `swarm/M141/lane/engine_hel.py`: EngineP specialised to a class on which everything is a polynomial in the orbit
    variable, with the level-5 sources beta3, bS[3], IS[5] taken from `swarm/M23/engine_g0.py`.
  - `helical_level5.py`: the symbolic level-5 test on that class.
  - `level5.py`: the pointwise level-5 test.
  - The second exporter: direct substitution into the Boozer equations E1-E5 (`swarm/M141/review/hel_direct.py`).
    It is the standard on which the helical level-5 result was ACCEPTED.
  - EngineP fully symbolic at order 4 does not fit 2 GB (`swarm/X71/brief/sep_p_order4.txt`). A class-specialised
    engine does fit.
  - Bad primes: p = 5 degenerates from level 5 on (`swarm/M141/BRIEF.md`).
- **Mod-p evidence.** M141's complete stellarator-symmetric censuses at p = 11 and 13 (levels <= 4 to order 40,
  T(s0) != 0, all symmetric constants) leave no non-Killing survivor with constant curvature outside the helical
  family. All leftovers there have kappa varying (`swarm/M141/result.md`, Results 6; the logs in
  `rounds/R16/cluster_out/M141_C11b/`, `M141_C13b/`).
  - This is CLAIM per prime, and only for the symmetric case.
  - The p = 7 census has 24 constant-curvature leftovers, all characteristic-7 artefacts (the p-curvature lemma,
    M141 REVIEW verdict 3).
  - C17b and C19 are still running.
- **Why it matters with X82** (X82 REVIEW, verdict 4, ACCEPTED). On analytic Euclidean full-profile filled tubes with
  a closed elliptic axis, K is Killing iff kappa and Hess Psi(N, L) are constant on an arc. Open questions 4 and 5
  there ask exactly for this theorem, and whether X28's branch describes every such tube.

## The brief writer's first test (exact; scripts and outputs in `swarm/X85/brief/`)

1. **Reduction** (`cc_system.py`, `runs/cc_system.txt`). Put k1 = 0, P' = P^2 + C(T) with
   C(T) = nu^2 - nu^2/k0^4 + 2 nu T/k0^2 in M141's reduced system, with no symmetry. KPP vanishes identically.
   - The flow is on (P, T, T') with T'' = T2cc (40 terms).
   - Levels <= 4 become R1 := C3hat|cc = 0 (268 terms; degree 3 in T') and R2 := Xi-hat|cc = 0 (1622 terms;
     degree 4 in T').
   - Both are affine in the level-4 constants. The flow contains only (k0, nu) and the level-3 constants.
2. **Control** (`cc_tests.py`). At three points of M141's helical family mod 10007 (`swarm/M141/lane/helical_points.py`)
   with T' = 0, T2cc, R1 and R2 vanish identically in P. Changing I4 or c12 by one breaks R1 and R2.
3. **Algebraicity at all constants** (`cc_tests.py`, `cc_faces.py` (i)).
   - The top T'-coefficients are free of the constants: -3P in R1, and 4(P^2 + 4T^2)/k0^2 in R2.
   - At the weight w(P, T, T') = (1, 1/2, 3/2) both top forms have full T'-degree. Their resultant is
     (16188868197/8) k0^-6 P^22 T^12.
   - So Res_T'(R1, R2) is nonzero for every specialisation of the constants (k0 nu != 0). On a non-helical orbit, T
     is algebraic over C(P), as in X73's first step.
4. **Places over P = infinity, T ~ tau P^a** (`cc_faces.py`; top order only; the asymptotic forms of T', T'' are by
   hand). X73's vacuum polynomials reappear.
   - **0 < a < 2.** Q2's top form is P^2 T^2/2 + (5/2) P T T' - T'^2, free of the constants. It forces
     (4a + 1)(a - 1) = 0, so a = 1.
     - At a = 1, R1's top is -9 tau^3 (tau^2 + 1) P^7 and R2's is -27 tau^4 (tau^2 + 1)^2 P^10/k0^2.
     - So only tau = +-i survives (T ~ +-iP), where S = o(P): the **isotropic sub-face**, complex only.
   - **a = 2.** Put mu = 1 + 2 nu tau/k0^2. Q2 gives (mu - 1)^2 (40 mu^2 - 23 mu + 1) = 0, and R1 gives
     mu (mu - 1)^5 = 0.
     - mu = 1 would mean tau = 0, so R1 forces mu = 0.
     - mu = 0 is excluded by Q2 (by hand: there T'' = o(P^4) while Q2's top is -tau^2 P^6/4).
   - **a > 2.** Q2's top is -T'^2 alone, giving 12a^2 - 4a = 0: excluded by level 3.
   - **a <= 0 (T bounded): the pressure constants enter at top order.** At a = 0 (T -> T* != 0) the top-order
     conditions are three polynomials in T*:
     - K2(T*) = 0 (the P^2-coefficient of Q2, quadratic in T*);
     - the P^4-coefficient of R1 (cubic in T*);
     - the P^6-coefficient of R2 (quartic in T*).
     - Their coefficients contain k0, nu, I2 and the level-3 constants only through beta = 4 b20 - 2 b02 + pp
       (`cc_face0_beta.py`).
     - Res_T*(K2, R1_P4) = (a square, which vanishes iff T* = 0 is a root) times
       27 I2^2 k0^4 + 1298 I2 k0^2 nu - 49 k0^6 beta - 98 k0^6 + 686 k0^4 nu^2 - 3637 nu^2 (`cc_face0.py`).
     - So at top order this face survives on a set of codimension about 2 in (k0, nu, I2, beta). Deeper orders and
       level 5 must decide it. For a < 0 (T -> 0) the reduced flow is singular.
5. **The stratum S = 0 identically** (T = +-iP, complex only; the reduction is invalid there; `cc_isotropic.py`).
   - Q2 becomes a quadratic polynomial identity in P, whose three coefficients are conditions on the constants
     (b11 enters with a factor i).
   - Not excluded by level 3 alone.

**Reading of the test.** X73's route transfers.
- Level 4 already gives algebraicity, uniformly in the constants.
- Level 4 excludes every place where T grows (a > 0), except the isotropic sub-face.
- What is left is where the reduced flow degenerates or the pressure constants enter at top order:
  - the bounded-T faces (a <= 0), with the constants in four combinations;
  - the isotropic sub-face a = 1, T ~ +-iP;
  - the stratum S = 0.
- In vacuum, the corresponding faces needed level 5. Expect the same.
- Note for the isotropic cases: R2 = S Xi on R1 = 0, so R2 loses information where S -> 0. Use Xi or Q3 itself there.

## What is wanted

1. **(CC_p), proved, or the obstruction located exactly.**
   - Close every place over P = infinity of the constant-curvature orbit, and the strata the argument divides by:
     T = 0 (`swarm/M23/theorem.md` Sec. 3, Remark (b): exchange the roles of P and T), S = 0, and anything else.
   - Use level 4 where it suffices and level 5 where it does not. Level 6 is not built (EngineP lacks the order-5
     sources).
   - If a face survives level 5 on a set of constants, give that set exactly. It is then a candidate, and the most
     interesting object this lane can produce: test its reality and its consistency at higher order in the Puiseux
     expansion, and say what level 6 would need.
2. **The structure of level 5 with pressure** (the second item above), as far as (CC_p) needs it, and in general if
   it fits.
3. **A second derivation of each decisive identity**, as M141's referee did for the helical case: direct
   substitution into E1-E5, or an independent engine. State exactly which statements rest on one engine.
4. **The scope**, with every guard:
   - k0 nu != 0, eta = 1, the particular beta branch;
   - complex or real data;
   - which places used which level;
   - whether the result holds on an arc or needs more.

**Early test of failure** (the first 1.5 h). Take the bounded-T face a = 0 at level 4, then level 5 along the
Puiseux expansion with the constants symbolic.
- If its conditions do not close, report it.
- The same applies if they close only after a case split that keeps growing with the order.
- Report the surviving set of (k0, nu, I2, beta, ...) and the orders reached.

**If it succeeds.** (CC_p) is the exact pressure analogue of [90f798f4].
- A pressure (R5) then holds iff every germ of levels <= 5 has constant curvature (Killing germs have helical axes).
- With X82 (verdict 4), on analytic Euclidean filled tubes with a closed elliptic axis, the area condition with
  pressure [5c4e1065] shrinks from two axis functions to one: the constancy of kappa. This assumes the tube's axis
  germ lies on X28's branch (X82 open question 5, unchecked); say whether your proof needs more than levels <= 5 of
  that branch.
- **Where a counterexample could still live:**
  - germs with non-constant curvature, which is the whole of a pressure (R5) apart from this class;
  - nu = 0, eta = 0, other beta branches;
  - non-analytic fields.
- In vacuum, the next step from here was curvature zeros and poles on algebraic orbits [58f63063], giving (R5) for
  algebraic orbits [c398917b]. With pressure that step needs item 2.

**If it fails.** The surviving faces and sets of constants are the answer: say what they are. A surviving set is
either the first non-Killing pressure germ with constant curvature at level 5 (a pressure analogue of P*, one level
higher), or an exceptional set that only level 6 can decide.

## Angle

Start from X73's route: algebraicity, then places at infinity. The first test shows that this route carries over at
level 4. Leave it if you see a better one, for example the first-integral form of item 2 applied directly to the
class.

## Setup

In the repository, with the cluster; Astra (Codex), effort max; cores 8-11, 2 GB on the workstation
(`swarm/sw run X85`); heavy steps go to the cluster. Time limit 4 h from the start time the orchestrator adds below.
Running beside you: X84 (cores 0-7, 3 GB); X81 is paused (cores 12-15).

## Reading

- `rules/LANE.md`.
- `swarm/X73/constant_curvature.md`, with `constant_curvature_certificate.py` (the vacuum proof and its face
  bookkeeping).
- `swarm/M23/theorem.md`, Sec. 0-3 and 6; `swarm/M23/engine_p.py`.
- `swarm/M141/BRIEF.md`, "The problem" and the first test; `swarm/M141/brief/reduce_p.py`.
- `swarm/M141/REVIEW.md`, verdicts 1, 2, 3, 8 (the helical case, the p-curvature lemma).
- `swarm/M141/lane/engine_hel.py`, `helical_level5.py`, `level5.py`; `swarm/M141/review/hel_direct.py`.
- This lane's `brief/` (the first test).
- Graph facts [90f798f4], [d5aef20e], [58f63063] (`swarm/sw facts show <id>`).

Start: 5 Dec 00:20 (the orchestrator). Time limit 4 h, to 5 Dec 04:20.
