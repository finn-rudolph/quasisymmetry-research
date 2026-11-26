Last updated 2026-11-26 13:36 by the prior-art checker of M101 (Claude Opus 5.5)

# M101 prior-art check: the face s = 0 (R11 I84, I87)

Question (orchestrator, 26 Nov): what M94's chain method (I84) and M96's stratified Cramer rule (I87) say on the face
s = 0, for the edge s -> 0 of (i)'s container E_T(R) and for the (ii-a) first target (f55883cb) on its container E_A
(4fdfb117). I87's concrete proposal: at s = 0 the 960 s of M96's (T2) vanishes, so Z = span(e_500, e_320, e_140,
e_311 - e_131) should leave col C, and the identity should become
[(kappa.c_P - kappa.c_u) + 13440 h t (kappa_311 - kappa_131)] q = kappa^T R (A z + b), a Cramer rule with the free
level-7 coordinate t (e7_0) as an unknown, with Pi depending on the family (K45, open).

Evidence words: `rules/COMMON.md`. Scripts and outputs: `swarm/M101/prior/`; every run through `swarm/sw run M101`
on cores 12-15 (about 40 core-minutes in all). Nothing here is refereed; my checks are internal.

## Answer in brief

1. **I87's premise is false: Z stays in col C at s = 0 (h != 0), and Pi does not depend on the family there.**
   Exact (a polynomial identity on M56's Q-model, `prior/s0_columns.txt`): at s = 0 the level-7 columns satisfy
   o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 = -1920 h (e_311 - e_131) + (entries on the rows 500, 320, 140 only), on all 28
   rows. (At general s the same combination gives -960 (2h + s) (e_311 - e_131) on the rows 311, 131: it is the
   s-type harmonic level-7 direction, M96 Sec. 5's idle direction (2h+s) g(Re zeta^7) + s s(Im zeta^7) read at
   s = 0.) With (T1) of 75e0c575, Z lies in col C at every jet with s = 0, h != 0. M96's Lemma 2 then goes through
   word for word at s = 0 (its other inputs, (T3) and (F), are identities in s; on s = 0 the family's level-7 part is
   d7 = 2h e7_0, K45): **kappa_311 = kappa_131, kappa^T M and Pi are constant on the free family at s = 0, h g != 0**.
   I87's t-term 13440 h t (kappa_311 - kappa_131) is identically zero; there is no Cramer rule "with t as an unknown".
   This closes K45's open item at s = 0 (M92 REVIEW verdict 4: "Pi's independence of the free values at s = 0 stays
   open") for h != 0.
2. **The Cramer rule at s = 0 holds, and is simpler than at s != 0: F4 and F5 drop out.** At every jet tested
   (8 slices (h, g, 0) at 53, 65519, 65521; all 54 Galois orbits of chart A, 2703 jets, 3 of them on H; exact mod p,
   M40's engine; CLAIM; `prior/s0_cramer_p65521.txt`, `prior/s0_cramer_p53_p65519.txt`):
   rank C = 26, dim K = 2, kappa_500 = kappa_320 = kappa_140 = 0 and moreover **kappa_311 = kappa_131 = 0 and
   kappa_302 = 3 kappa_122** for every kappa in the left kernel K of C; phi = kappa^T R kills A and
   phi(b) = q (kappa.c_P - kappa.c_u); K, S and rank M are the same at e7_0 = t1, t2 and at a random family point.
   Hence, with v = q (1, -1):

       q S (1, -1)^T = L' (F1, F2, F3)^T,      L' = [5 kappa_104, 4 kappa_113, 3 kappa_122] (2 x 3),

   rank L' = 2 at every orbit. The control at s != 0 ((13, 8, 5) mod 53, T3) has e_311 outside col C, so
   kappa_311 != 0 there, as in M96.
   The span facts behind it are **exact** (`prior/s0_span_bareiss.txt`, Bareiss over Z[jet, h, g], 0.6 s): at s = 0
   the odd columns of levels 6-8 have rank 13 and e_311, e_131, e_302 - 3 e_122 lie in their span over
   Q(e3_*, e4_*, h, g); every maximal minor found has the factor h^4 G0, G0 := e3_1 - 3 e3_2 + 20 h e3_3, so the span
   facts hold at every jet with s = 0 and h G0 != 0. G0 is M63's Omega_0 up to a factor: Omega_0 = -13440 h G0 at all
   10 orbits tested (`prior/s0_guard_omega.txt`; CLAIM mod 53, a linear identity in the 3-jet), the locus where rank A
   drops to 6 at s = 0 (f306189d); on it rank C falls to 25 and the span facts fail at random jets
   (`prior/s0_span_offcover_guard.txt`). Control: at s = 1 e_311 and e_302 - 3 e_122 are not in the span (exact), and
   at random jets with s != 0 not in col C (`prior/s0_span_offcover.txt`, mod 2^31 - 1).
   So, **exact (argument here, unrefereed): for every jet with s = 0 and h g Omega_0 != 0, every kappa in K(y) has
   kappa_311 = kappa_131 = 0 and kappa_302 = 3 kappa_122, and q S (1, -1)^T = L' (F1, F2, F3)^T**; the point tests
   above are its check in M40's engine.
3. **What it localises (ii-a) to.** For s = 0, h g q Omega_0 != 0: F1 = F2 = F3 = 0 forces (1, -1) in Pi, i.e. the jet lies
   in E_A (no rank assumption, as M96's Corollary 3); on E_A, L' F' = 0, so where rank L' = 2 the
   first target at stage 10 over (h, g) is: at no jet of E_A do the coordinate of (F1, F2, F3) on the line ker L', F4
   and G = [x^3 z^3](Phi_6) (F5 = -Omega_0 G at s = 0, f306189d) vanish together (where Omega_0 = 0 a sixth
   functional, l5o, joins). Three functions on E_A, which is finite modulo the free families (a count; M92 REVIEW
   verdict 2), against M96's three functions on the curve E_T for (i).
   This sharpens 4fdfb117's localisation (stage 10 => E_A, via M40 Theorem 2) but does not make E_A computable:
   its completeness is E_T's plane-section wall (K88, K63). No new route to f55883cb over Q.
4. **I84 (the chain method at s -> 0) is answered in substance by M92 and K45.** In a chart that holds e7_0 the even
   system has no rank drop at s = 0 (M92 REVIEW verdict 4); the s-pivots of M70's EC9 (e3_0 .. e7_0 with
   s, s^2, .., s^5, `swarm/M94/elimpivots.txt`) belong to its elimination order and to the chart that holds e7_4
   (d7 has e7_4-component 7s), not to the jet. So nothing escapes at E_A ends and there is no Lemma L analogue: the
   limit is a regular zero of the full s = 0 problem (M92 verdicts 1-2: smooth branches of E_T end there). By
   continuity of F1..F5 there, a near-failure of (i) at stage 10 can accumulate at an E_A end only if the limit jet
   fails the (ii-a) first target (heuristic; the analogue of K91's reduction of the g-edge to (AX0)). The other ends,
   on Gamma = {s = 0, q = 0} (q/s bounded, M92 Sec. 2), have limits with nr2 = 0, where (ii-a) excludes a stage-10
   limit only if ni2 != 0 (second target, dc3f3ff7); limits with nr2 = ni2 = 0 are not excluded. That is the only
   unexplained piece, and it bears on no route to Theorem 1 (K66).

**Recommendation: no lane.** I87 is settled by the first test (premise refuted; the identity at s = 0 found and
simpler); I84 has no remaining question worth a lane. A short referee should grade items 1-3 (Sec. 6).

## 1. Closest earlier attempts

- **M96** (`swarm/M96/theorem.md`, `result.md` Sec. 6 item 3, Sec. 7 N4; REVIEW verdict 14): the Cramer rule
  S v = L F on h g s != 0 (6cde18ab, 75e0c575, 2755f7f2); N4 is I87 (not computed; "Z leaves col C" read from the
  vanishing of 960 s alone, heuristic, the referee: "consistent with (T3)"). Nothing computed on s = 0.
- **M92** (prior-art check, `PRIOR_ART.md` T2-T5, `REVIEW.md` verdicts 1-4): E_T followed to s = 0 (E_A ends with
  q != 0 and bounded jets in the e7_0 chart; Gamma ends with q/s bounded); the free set at s = 0
  {e7_0, e8_0, e8_2, e8_5, e8_6}; the even Jacobian regular in the s = 0 coordinates, singular with e7_4 held;
  Pi's direction unchanged under the free values at three F_53-rational H-jets (CLAIM, one prime; the referee kept the
  question open). A certified real E_A jet (5b284e96).
- **M63** (`result.md` Sec. 4-5): at s = 0 the left kernel of A is spanned by [x z^5], [x y z^4], [x^3 z^3],
  [x y^2 z^3], [x^3 y z^2] + [x y^3 z^2] where Omega_0 != 0 (f306189d); test at (1, 6, 0) mod 65521.
- **M94** (`result.md` Sec. 5 item 6, I-d; `PRIOR_ART.md` (a)): the g-edge (shear chain, Lemma L, two classes; K91);
  s -> 0 proposed, not done; CORE10 row slopes at 181 s -> 0 stretches bimodal (0 or 1) in M70's kernel form,
  which is singular at s = 0 (K45).
- **M40, M64, M52, M61, M83-M86**: the first target in line coordinates (mod p everywhere, f55883cb; over Q the
  integral-model route on g0 = 6, 3bf648c8); M40's case table at s = 0 (E_A, chart B, q = r = 0).

## 2. What is new

- The exact column identity at s = 0 (item 1) and with it Lemma 2 and the constancy of Pi on the s = 0 families
  (h != 0). It refutes N4's mechanism: the e_311 - e_131 direction is carried at s = 0 by the s-type level-7
  harmonic combination (coefficient -1920 h), not by o7_0.
- The s = 0 form of the Cramer rule with L' of size 2 x 3 (F4 and F5 absent), and the span facts behind it
  (e_311, e_131, e_302 - 3 e_122 in col C at s = 0 only). Neither was predicted (N4 expected kappa_311 != kappa_131).
- Not new: the localisation of (ii-a) to E_A (4fdfb117, M40 Theorem 2); the s -> 0 ends of E_T (M92); the chart
  change at s = 0 (K45).

## 3. Expected failure mode

For I87 as posed: none left, the premise is refuted. For anything built on item 3: E_A's completeness (K88): the
three functions must be evaluated at every point of E_A (or of E_A(R) cap D_ell,0 for Theorem 1), and no method lists
them (E_T's plane-section wall). The identity gives an explicit certificate only off E_A, the part that was never the
difficulty. For I84: the Gamma ends need the s = 0, q = 0 jets, where M40's engine needs chart B or no chart, and
their study would explain CORE10's row orders without changing any statement.

## 4. Cheapest decisive first test: what was run

Tools unchanged: M56's Q-model (`swarm/M56/runs/qmodel.pkl`, sha256 9176e3015d386a79), M63's `m63lib.Slice` (M40's
engine; at s = 0 it reduces itself, free set {e7_0, e8_0, e8_2, e8_5, e8_6}, chart A = q != 0), M96's `m96lib.Ctx`.

- **T1. The z-type rows of every odd column at s = 0** (`prior/s0_columns.py`, `.txt`; exact over Q, 49 s). No single
  column is c h (e_311 - e_131), but o7_1..o7_4 are jet-free on the z-type rows and on the stage-8 rows 400, 220, 040,
  and o7_1 + 6 o7_2 - 20 o7_3 + 6 o7_4 = -1920 h (e_311 - e_131) + (rows 500, 320, 140) on all 28 rows. Also
  D|_{s=0} = 2h dM/de7_0 has row 311 = -13440 h on q11 only (row 131 the negative), as N4 said: it lies in Z.
- **T2. The Cramer rule at s = 0 at points** (`prior/s0_cramer.py`; exact mod p; outputs `prior/s0_cramer_p65521.txt`:
  (3, 7, 0), (-5, 11, 0), (1, 6, 0), 24 orbits, 1014 jets; `prior/s0_cramer_p53_p65519.txt`: (1, 22, 0), (2, 34, 0),
  (13, 8, 0) mod 53, 20 orbits, 1013 jets, 3 H-orbits (rank S = 1); (1, 7, 0), (2, -3, 0) mod 65519, 10 orbits,
  676 jets). At every orbit of every slice (all degrees): the checks of Answer item 2, M63's functionals kill A
  (LA_ok), the F-form q (kappa.c_P - kappa.c_u) = 5 k104 F1 + 4 k113 F2 + 3 k122 F3 + 2 k311 F4
  + 3 (k302 - 3 k122 + 8 h k311) G with the G-term zero, and I87's prediction for the change of kappa.c_u
  (-13440 h (t2 - t1) (kappa_311 - kappa_131)) holds trivially (both sides 0). No E_A orbit at these slices (E_A has
  about one F_p-point per Q-component of the plane, K54), so L' F' = 0 on E_A is tested only through the proof.
  (13, 8, 0) mod 53 has 337 points instead of 338 (a degenerate fibre at a small prime, K54; also in M92's run).
- **T3. Which odd levels carry the targets** (`prior/s0_k311.py`, `.txt`; mod 53): at s = 0, e_311, e_131 and
  e_302 - 3 e_122 lie in span(o6..o8), e_311 - e_131 in span(o7, o8); at (13, 8, 5) e_311 and e_302 - 3 e_122 are
  not in col C, e_311 - e_131 is in span(o7, o8).
- **T4. The same off the cover** (`prior/s0_span_offcover.py`, `.txt`; mod 2^31 - 1, random values of all 33 even
  kernel coordinates and (h, g)): identical at 4 random jets with s = 0; at 4 random jets with s != 0, e_311 and
  e_302 - 3 e_122 are never in col C. So the span facts are identities in the jet at s = 0 (probabilistic).
- **T5. Exact span facts** (`prior/s0_span_bareiss.py`, `.txt`; python-flint fmpz_mpoly, Bareiss over
  Z[e3_*, e4_*, h, g], the 17 odd columns of levels 6-8 on the 18 rows they touch at s = 0): rank 13; rank 13 with
  e_311, e_131, e_311 - e_131 or e_302 - 3 e_122 appended (in the span); four pivot orders give maximal minors
  c h^4 e3_3 G0 and c h^5 G0 (gcd c h^4 G0). At s = 1 the same rank 13, and e_311, e_131, e_302 - 3 e_122 raise it to
  14 (not in the span), e_311 - e_131 does not. (A first sympy attempt at an explicit solve was stopped after 15 min,
  superseded by this.)
- **T6. The guard** (`prior/s0_guard_omega.py`, `.txt`; mod 53, 10 orbits of (13, 8, 0), (1, 22, 0)):
  Omega_0 = -13440 h G0 and q = -2 e3_3 at every orbit; `prior/s0_span_offcover.py 4 guard`
  (`prior/s0_span_offcover_guard.txt`): at random jets on G0 = 0, s = 0, rank C = 25 and e_311, e_302 - 3 e_122 are
  not in col C, e_311 - e_131 is (T1).

What would change the reading: a referee finding that M40's engine at s = 0 is not the reduction of the Q-model
(M70's check covered h g s != 0). On the cover the exceptional set of the reduced form is Omega_0 = 0 (a curve over the
(h, g)-plane, where the general form with the G-term and possibly rank C = 25 apply); it was not met at any tested jet.

## 5. Required reading (for the referee, or for a lane if the user wants one)

Facts (`swarm/sw facts show <id>`): 75e0c575, 6cde18ab, 2755f7f2, f306189d, d23b8cb5, ae63ff29, 176699ef, 4fdfb117,
5b284e96, f55883cb. Files: `swarm/M96/theorem.md` (Sec. 0-4), `swarm/M96/q2_exact.py`, `swarm/M92/PRIOR_ART.md`
(Sec. 2, T5) and `swarm/M92/REVIEW.md` (verdicts 1, 2, 4), `swarm/M63/result.md` Sec. 4-5 (Omega_0, the s = 0
left kernel), this file and `prior/`. Knowledge: K45, K71, K88, K91.

## 6. Recommendation

**Do not launch a lane.** The orchestrator proposed an exploration lane; I disagree. The first test answers I87:
the proposed mechanism does not exist (exact), Pi is constant on the s = 0 families (exact, h != 0), and the
identity at s = 0 is M96's with v = q (1, -1) and with F4, F5 absent wherever h Omega_0 != 0 (exact; checked at
2703 jets mod p). What it localises (ii-a) to is E_A with three functions, which changes no
proof plan (K88). I84 has no open question that bears on Theorem 1; neither idea should be carried over.

**Short referee (Opus, fresh context, about two hours)**:
- T1's identity: rerun (or recompute with an independent engine, e.g. the M96 referee's `review/ref_lemma1.py`
  adapted to s = 0), and read Lemma 2 at s = 0 (M96 `theorem.md` Sec. 2 with (T2) replaced by T1's combination; (FAM)
  at s = 0: level-7 part 2h e7_0). Candidate: a note or a new fact "Pi constant on the free families at s = 0,
  h g != 0"; K45's open sentence closed for h != 0.
- The s = 0 identity in its general form, q (kappa.c_P - kappa.c_u) = 5 k104 F1 + 4 k113 F2 + 3 k122 F3 + 2 k311 F4
  + 3 (k302 - 3 k122 + 8 h k311) G (proof: M96 Theorem 1's with (RC) at s = 0 and Lemma 2 at s = 0; (LK) is not
  needed, the expression in F1..F4, G is algebra once kappa vanishes on 500, 320, 140 and kappa_311 = kappa_131),
  and the reduced form q S (1, -1)^T = L' (F1, F2, F3)^T off h Omega_0 = 0 (T5; the identification of the guard
  with Omega_0, T6, is CLAIM mod 53: check it by hand from m96lib's Omega and the canonical level-3 transform);
  Corollary: F1 = F2 = F3 = 0 => E_A at s = 0, h g q Omega_0 != 0. Candidate: a fact under the (ii-a) group, exact.
  The locus Omega_0 = 0 on the cover (rank C = 25 there?) is a separate statement.
- T2-T4, T6 as CLAIM (one engine at points). h = 0 on s = 0 is outside all of this (T1's coefficient and D vanish there;
  K45's sixth direction e7_5).
- `rounds/R11/IDEAS.md`: I87 "answered (premise refuted)", I84 "not to be carried over", with pointers here.

What the brief had to give up against the question: the lane itself. "A Cramer rule with t as an unknown" is replaced
by the statement that t does not enter; "what it localises (ii-a) to" is answered (E_A, three functions); I84's row
orders and the Gamma ends are left as unexplained curiosities, not as questions.

Optional, not needed (the user chooses): M92's open end, stage 10 at the certified real E_A jet 5b284e96 (F1..F5 and
L' F' = 0 there; the only test of the identity at an E_A jet), needs a stage-10 evaluator in floats at s = 0, which no
lane has (CORE10 and M70's cores are invalid at s = 0): about half a day on Opus.
