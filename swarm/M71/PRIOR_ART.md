Last updated 2026-11-22 13:14 by the prior-art check of M71 (Claude Opus 5.5)

# M71 prior-art check: the trust base, a full read of M25's line system with M64's gauge identity

Question (orchestrator and the user, 22 Nov): a full read of M25's line system (`swarm/M25/theorem.md`: Lemma 1,
Props. 2, 4, 5, Lemma 3 [7a77245e]), with M64's gauge identity [d3987f71] as a new tool, so that Theorem 1
[c288533e] goes from "proved in outline" to proved (modulo (AX) on D_ell); and whether qexp's Fact E [8da8c3b8]
still matters after M62.

**Short answer.** The question is sound but too wide, and partly answered already. Theorem 1 uses only Lemma 1,
Lemma 3 (with Sec. 2.1's expansion) and five explicit polynomials, (L13) = R1, T11_re/im, D11_re/im, which Lemma F
reads from `swarm/M25/runs/stage6_real.pkl`. Lemma 1 is already proved twice outside M25 (M26 Prop. chionly; M64 v1).
The one input that had never been checked against an independent Cartesian computation was (L13) at normal degree 3.
The first test did that check. R1 is now an exact symbolic identity in a second engine. T11 and D11 agree exactly at
5 random general points x 10 variants, with factors predicted in advance. No gap was found. What remains is small
(about 4-6 hours): Lemma 3 to proof level, the symbolic version of the T11/D11 check, making the cited pkl
reproducible from git, and a written verdict per step. Props. 2 (general n), 4 (b) and 5 (a)-(c) are not used by
Theorem 1 (they served Theorem L / (P_G)). Recommendation: **launch changed** (restricted scope), Opus max.

## 1. What the in-outline acceptance left unchecked (Q1)

referee_round3 M25 (the only verdict on M25): "Lemma 1 (...), Proposition 2 (structure of the hidden conditions),
Lemma 3 (line functions (k, h, a, g, s) and the strain identity), Proposition 4 (level 1 is one real ODE; at zero
strain (B) reduces to U_re = 0 where 8kh + g != 0), Proposition 5 (level 3; generic phase space 12-dimensional):
ACCEPTED in outline (exact checks rerun)." Rerun: `t2_validate.py 1 1`, `t3_level1.py`, `t24_exact_check.py`,
`t20_pjet_test.py`, two slices. No line-by-line reading is recorded.

| M25 step | What it says | Checked in round 3 | Not checked then |
|---|---|---|---|
| Lemma 1 | on W != 0: E <=> Delta chi = 0, T = 0, D = 0; witness u = N/W, unique | nothing rerun (hand proof, 12 lines, complete) | a referee's line-by-line read |
| Sec. 2.1-2.2 | harmonic expansion of odd chi; gauge invariants lambda, gamma_m; covariant d/dx; i-free formulas J, V, Lam | `t2_validate.py 1 1`: Cartesian vs linesys at **normal degree <= 1 only** (W, T_10, D_10; NT = 1; M25 NOTES 01:20 says the same) | normal degree >= 2 (where T11, D11 live) |
| Prop. 2 | T = D = 0 <=> (Delta^k T)_{p,0} = (Delta^k D)_{p,0} = 0; pivot -(n+4)...(n+1) V00 of gamma_(n+4) for all n; stages, linearity | t2_validate (degree <= 1) | `tower.py`'s stage assertions, `t27_pivots.py` (n = 1, 3, 5) not rerun; the all-n argument is a sketch ("leading part ... 2 W (u0.grad)(B0.grad)^3 chi_(n+4)"; "Delta lowers nothing") |
| Lemma 3 | k, h, a, g, s; (a) u_c c_1 = 1 - ia, V00 = -2gk(a+i); (b) 24 gamma_3 = ...; (c) strain, (E0) | t24 (on the axisymmetric family only) | t11, t33 (random data) not rerun; no hand check of (b) |
| Prop. 4 | (a) E1 = D^0_1 + (lambda+lambdabar) T^0_1 = i g R1, R1 real, 42 terms; (b) zero-strain identity S1 = ... U_im, U_re | `t3_level1.py` (factorisation) | t10, t12, t15, t25, t28 not rerun; nothing independent of linesys |
| Prop. 5 | T11, D11 after the gamma_5 elimination; pivots of g''', k''''; CA; no second condition; 12-dim phase space | t20 (pjet vs CA, proportional on one slice), t24 (CA = 0 on the exact solution) | t13-t16 not rerun; T11, D11 never compared with a Cartesian computation |

Since round 3, outside M25:
- M26 (`swarm/M26/stellarator_vacuum.tex`): Prop. chionly (a) is Lemma 1 with a full proof, and (b) is its jet
  version. Lemmas linefn, nf and third are Lemma 3 (a), (c) and (E0), with hand proofs. `checks/c05_jets.py` and
  `c06_chionly.py` check them in sympy. referee_round3 M26 reran c01-c08 (ALL OK). It accepted the stage formulations
  ("proved in the document. ACCEPTED") and spot-checked the other lemma proofs.
- M31 `check_dict.py` (rerun by M31's referee): qexp's parametrisation (a, m, s) -> (c_1, c_3) reproduces
  u = N/W, W = 2kgb^6, the strain s and m = u_c, exactly on random data (x-orders 0..2).
- M27 Fact 1 (ACCEPTED): (L13) vanish identically on the symmetric family (all a_i symbolic). This is exact, but
  only on that family.
- M35 (pressure line system, an independent engine): its vacuum limit reproduces R1 exactly (M35 REVIEW v2, v5).
  M35's referee named the missing piece for its own line system: "the Cartesian identity with all jets symbolic
  (not only at sample points)". That is the standard to meet here.
- M64 v1 (ACCEPTED, proved): the off-shell gauge identity and the syzygy (below).
- M62 v1, v4 (ACCEPTED, exact): qexp = e50 polynomial by polynomial for the calls behind the exact (AX) facts.
  Shared: the model (Sec. 2.1, Lemma 1, Lemma 3) and python-flint.

## 2. What M64's identity proves, and what it does not (Q2)

M64 (1)-(2): for every harmonic chi with W != 0 and u := N/W: u.B = 1, u(F) = u(G) = 0, W^2 [u, B] = T A',
W^2 div u = -D, A'.grad(T/W^2) = B.grad(D/W^2).
- **Lemma 1 (b): proved by it directly.** T = D = 0 gives [u, B] = 0 and div u = 0. Uniqueness: a witness has
  u(F) = u(G) = 0 and u.B = 1. Lemma 1 (a) is the on-shell identity u(F) = 0 (M18, M26 Lemma id), three lines; I
  re-derived both parts for this check, and they are correct as written in M25.
- **Lemma 3 off shell.** T and D are sigma-odd, so they vanish on l. Hence [u, B] = 0 and div u = 0 on l for
  u = N/W, for every odd harmonic chi with W != 0, not only for solutions. M26's proof of Lemma third uses only these
  values on l and u.B = 1, so (E0) and Lemma 3 hold off shell. That makes qexp's (a, m, s) parametrisation onto
  {W != 0}. Theorem 1 does not need this, since it inserts the jets of a solution; the existence-type facts do.
- **The automatic half of Prop. 4 (a)** is the degree-0 part of the syzygy on l. At c_1(0) = 1, A' = -2k e_z, so
  -2k d_z T = d_y D there, i.e. Re D_{1,0} = 2k Im T_{1,0}, i.e. Re E1 = 0: level 1 gives one real equation. The
  higher-degree parts give Prop. 2's "Count" (one D-condition per level; M64 Sec. 4's relations R[i,j,k]).
- **Not given by M64:** Lemma 3 (b) (the explicit gamma_3 dictionary), the explicit polynomials (L13), Prop. 2 (i)
  (pivots for all n), Prop. 5. M64's dictionary (qexp's per-stage blocks = M63's jet-model columns, stages 5-11,
  exact) checks only the linear parts in the top unknowns. So the identity is an independent proof of the reduction
  (Lemma 1), which was already proved. It does not touch the computational content, where the residual risk was.

## 3. What Theorem 1 actually uses (Q5), and the restricted read

M27 Theorem A's proof (l. 166-180; X40 REVIEW v13) uses from M25:
1. Lemma 1 (a): on a solution T = D = 0, so every Taylor coefficient vanishes at every stage (this is "(AX) at
   finite stages"), and u = N/W (uniqueness, analyticity, anti-invariance).
2. Lemma 3 with Sec. 2.1 and M27 (1.1): the line functions, their analyticity, (E0), u_c c_1 = 1 - ia,
   U = c_1 (u_c)'' (U = 0 iff u|_l is affine), s the strain. The gamma_3 dictionary (b) enters twice: in the real
   form of (L13) (`realvars.py`) and in qexp's / e50's parametrisation of c_3.
3. (L13): R1 = Im E1 / (-g) (Prop. 4 (a)) and T11, D11 = (Delta T)_{1,0}, (Delta D)_{1,0} after the polynomial
   elimination of gamma_5, gamma_5' (`t13_stage6.py`), with only powers of k, g (and constants) removed. Lemma F
   reads nothing else.
4. For the exact (AX) facts: qexp's rows are by definition Taylor coefficients of the Cartesian T, D (M31 Sec. 1.2).
   Necessity needs only that each exported row is a Q[h0, g0, s0][1/g0]-combination of them. That holds for any
   polynomial elimination: the substituted forms differ from the originals by multiples of the pivot rows, and only
   the stripped contents (powers of g0) must be non-zero.

Not used by Theorem 1: Prop. 2 beyond "components of T, D vanish" (the all-n pivots, the stage and linearity
claims, the "if" direction, the Count); Prop. 4 (b); Prop. 5 (a)-(c); the umbilic remark; Sec. 6 (Theorem L).
These served Theorem L / (P_G), now superseded by Theorem A. Other users of [7a77245e]: M34's Lemma F0
(Theorem A0) reads (L13) only. M35 reads R1. X40's bounded continuation [e6dbe69f] uses "the harmonic elimination of
M25 Prop. 2", i.e. the per-stage c-jet pivots (Fact E type). M27's engine (pjet2) uses linesys at stages <= 10
(CLAIM-level facts only).

## 4. Fact E (Q4)

- After M62, Fact E's conclusion (conditions = the elimination ideal off the guards) holds exactly for the eight
  calls behind the exact facts (M62 v1, v4). What is left there is the shared model, which is Sec. 2.1 + Lemma 1 +
  Lemma 3, i.e. item 3's restricted read.
- For Theorem 1 and every nonexistence (unit-ideal) fact, only necessity matters (Sec. 3 item 4). It is elementary
  once the model is right. Fact E "in full" (equivalence, i.e. no condition lost) matters only for existence-type
  facts: stage-9 covers (536 sheets), "fails at stage 9" CLAIMs, E_T points, X40's closure, refutations.
- To close it in full: either Prop. 2 (i) for all n, by the symbol argument (the top-order part of T on l is
  2 W u0^i B0^j B0^k B0^l d_ijkl chi, whose w^n component has c_(n+4) with pivot -(n+4)...(n+1) V00 and
  V00 = -2 g0 i at a = 0, k = 1: rational x g0, as Fact E says), plus triangularity in the derivative jets; or the
  per-call logs (qexp prints the pivots and "pending []" for every stage). Either takes 1-2 hours. The user decides
  whether it is in scope.

## 5. First test (run, about 50 minutes, cores 8-11, ulimit -v 3 GB)

Chosen step: (L13). It is the input of Lemma F and the only M25 content that never met an independent Cartesian
computation (t2_validate covered normal degree <= 1, and T11, D11 come from degree 3). M64 does not replace it.

- `prior/cart_L13.py` (own code, python-flint, no M25/qexp code): chi from random c_1 (c_1(0) = 1), c_3, c_5, c_7
  (exactly harmonic, checked); T, D in (x, y, z) to degree 3; k, h, a, g as power series from their geometric
  definitions (u = N/W); the stored polynomials of `stage6_real.pkl` (sha256 d49b230d...2828) evaluated at those
  jets. R1 tests: Re E1 = 0; E1 independent of c_5; Im E1 / R1 the same along stage-5 directions. T11, D11 tests:
  c_5(0), c_5'(0) solved so that T_{1,0} = T_{1,0}' = 0 at the point. Then Re, Im of phi i (Delta T)_{1,0} and
  phi (Delta D)_{1,0} (phi = aT^3 conj(aT), aT = -120 V00 from the Cartesian G; exponents from `prior/degrees.py`)
  must be proportional to the stored T11_re, T11_im, D11_re, D11_im. The ratios must not change along stage-6
  directions, nor under 6 random changes of every jet of stage >= 4 (each re-solving c_5). Negative control: one
  coefficient of T11_re + 1.
  **Result** (`prior/cart_L13_seed1..5.txt`): ALL OK at 5 seeds (general points, a0 != 0). The ratios do not depend
  on the seed and are exactly the predicted factors: Im E1 = -g R1; ratio(T11) = -(240^4/2) k^2 g^4;
  ratio(D11) = 240^4 k^3 g^4. So T11 = -2i k^2 (1+a^2)(a+i)^2 (Delta T)_{1,0} on Th_{1,0} = Th_{1,0}' = 0, and only
  powers of k, g and constants were stripped, as M27 states. The negative control is detected.
  Level: exact at sample points (K38). It is the first Cartesian check of M25's normal-degree-3 output.
- `prior/symb_probe.py`: the same Cartesian T, D with all 22 jets of stage <= 6 symbolic take 3 s (T 3909 terms,
  D 5902). The symbolic route is not walled.
- `prior/symb_R1.py` (all jets of stage <= 7 symbolic, 30 unknowns plus 1/k0, 1/g0; Im c_3(0) traded for g0 by an
  affine change of coordinates): W(0) = 2 k0 g0, Re E1 = 0, Im E1 + g0 R1_stored(jets) = 0 and "E1 is free of c_5
  and c_7", all identically. Negative control detected. 5 s. **R1, the level-1 input of Lemma F, is an exact
  symbolic identity in an independent engine** (plus the gauge reduction to c_1(0) = 1: a rotation about l and a
  scaling, under which k, h, a, g are invariant).

What the test measured: no discrepancy between M25/M27's (L13) and an independent Cartesian computation, symbolic
for R1 and at random rational points for T11, D11. The predicted factors were confirmed exactly, which also
checks the realvars dictionary (Lemma 3 (a), (b)) at those points.

## 6. Closest earlier attempts

- referee_round3 M25 (Sec. 1): the outline acceptance.
- M26 (`stellarator_vacuum.tex` Sec. 4-6, 9; `checks/`): Lemma 1 and Lemma 3 (c) re-proved by hand, with
  independent sympy checks. Jet models of stages 6-11 not re-implemented ("only level 5, which agrees").
- M31 `check_dict.py`, `cmp_m27.py`: qexp's dictionary on random data; qexp vs M27's engine (spans mod p).
- M27 Fact 1, `fx3_check.py`: (L13) on the symmetric family; Lemma F's table vs the nonlinear (L13).
- M35 `v1_vacuum.py`: R1 reproduced by the pressure system's vacuum limit (exact).
- M50/M62: the exporter link qexp = e50, exact; shared model not tested.
- M64 v1: the gauge identity (Lemma 1 (b) off shell, the syzygy).
- R8 RESULTS Sec. 3 row 1 already listed "full read of M25 Lemma 1, Props. 2, 4, 5" as the next step. No lane tried it.

## 7. What is new in the proposal

The independent Cartesian check at normal degree 3, symbolic. The off-shell reading of Lemma 3 through M64's
identity. The restriction of the read to what Theorem 1 uses. Nothing else: the hope that M64's identity is "an
independent derivation of the core of M25's reduction" is right only for Lemma 1, which was already proved.

## 8. Expected failure mode

- A mathematical gap is now unlikely. The step most likely to hide one passed: R1 symbolically, T11 and D11 at
  random points with exact factors.
- Size: the symbolic T11/D11 identity needs the solution of T_{1,0} = T_{1,0}' = 0 (affine in c_5(0), c_5'(0), with
  determinant ~ |aT|^4, non-monomial through 1 + a0^2). Fraction-free substitution (multiply by det^deg) should fit:
  T, D are 4-6k terms. Fallback: exact samples at many seeds plus a written code read of `linesys.py`,
  `realvars.py`, `t13_stage6.py` as a derivation.
- Scope creep into Props. 2, 5 in general (not needed) or into Theorem L.
- Process: [7a77245e] bundles statements Theorem 1 does not use. An upgrade needs either a split of the fact or a
  read of everything (Sec. 9).
- The cited pkl is git-ignored and its hash is recorded nowhere before this check (K69). The lane must make (L13)
  reproducible from git.

## 9. Required reading for the lane

`swarm/M25/theorem.md` (all; Sec. 1, 2.1, 3, 4 (a) in full); `swarm/M27/theorem.md` Sec. 0-3; `swarm/M26/
stellarator_vacuum.tex` Sec. "The symmetry line" (Lemmas linefn, nf, third), Prop. chionly; `swarm/M64/result.md`
Sec. 1.1, 4 and `swarm/M64/REVIEW.md` v1, v5; `swarm/M31/theorem.md` Sec. 1; referee_round3 sections M25, M26, M27, M31;
`swarm/X40/REVIEW.md` v13; `swarm/M35/REVIEW.md` v2 (the standard: Cartesian identity with all jets symbolic);
`swarm/M62/REVIEW.md` v1, v4; knowledge K38, K57, K69, K23; facts `show` 7a77245e, 8da8c3b8, c288533e, d3987f71,
73a41666, 4031ca90; the scripts `swarm/M25/linesys.py`, `realvars.py`, `tower.py`, `t13_stage6.py`, `t2_validate.py`;
this check's `prior/`.

## 10. Recommendation

**Launch changed**: a short target lane, **Opus max**. It is a verification and read, not a structural question,
so Fable is not needed. Cores 8-11 or any free block of 4, 3 GB, no cluster, about 4-6 hours, then a referee
(1-2 hours).

What the brief gives up or changes against the question, and why:
1. **Scope restricted** to what Theorem 1 and the exact (AX) facts use: Lemma 1, Sec. 2.1, Lemma 3, (L13), Fact E's
   necessity. Props. 2 (all n), 4 (b) and 5 (a)-(c) are recorded as "not used by Theorem 1" and read only if time is
   left. A full read of them would cost about as much again and change no theorem.
2. **Lemma 1 is not redone**: it is proved (M25's proof is complete; M26 Prop. chionly; M64 v1). The lane records a
   one-paragraph verdict.
3. **The main item is computational**: the symbolic Cartesian identity for T11, D11 (R1 is done here), and Lemma 3
   (b) symbolic. This meets the standard M35's referee set ("Cartesian identity with all jets symbolic").
4. **M64's identity is used where it helps**: Lemma 1 (b), Lemma 3 off shell, Re E1 = 0. It is not used as a
   replacement for the explicit polynomials, which it cannot give.
5. **Fact E**: necessity written as a short proof (closes it for Theorem 1). Fact E in full (Prop. 2 (i) for all n)
   is optional, for the user to decide.

For the user to decide: (a) the restricted scope; (b) whether the referee may split [7a77245e] into the part Theorem 1
uses (upgradable) and the rest (stays in outline); (c) whether Fact E in full is in scope (it matters only for
existence-type facts); (d) optionally, the same symbolic Cartesian check for M35's line system with pressure
[992e4afc] (Theorem A_p's footing; same tool, about 1-2 hours more).
