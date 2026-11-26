Last updated 2026-11-26 14:24 by the prior-art checker of M103 (Claude Opus 5.5)

# M103 prior-art check: the Cramer rule on the wall g = 0 (R11 I85) and U37

Question (orchestrator, 26 Nov): does M96's stratified Cramer rule S v = L F (6cde18ab) extend to the wall g = 0,
where v = (q + 4hs)(1, -1)? If so, I82's Z_0 (no common zero of F1..F4 on (AX0)'s stage-9 jets) would lie in
V ∪ P, with V = {q + 4hs = 0} and P = {(1, -1) in Pi}. Is the rule proved, what does it localise Z_0 to, does it
explain the census and M97's `[1]`, and does it explain U37 (q + 4hs small at some (AX0) jets)?

Evidence words: `rules/COMMON.md`. Scripts and outputs: `swarm/M103/prior/` (each output starts with its command).
Every run went through `swarm/sw run M103` on cores 4-7, at most two at a time. Nothing here is refereed, and my checks
are internal.

## Answer in brief

1. **The rule holds on g = 0, with the same proof.** Let y be an invariant stage-9 jet over (h, 0, s) with h s != 0
   (an (AX0) stage-9 jet of M40's model). Put w := q + 4hs = -2 e3_3. Then every kappa in the left kernel K(y) of C
   has kappa_500 = kappa_320 = kappa_140 = 0, kappa_311 = kappa_131 and kappa_302 = 3 kappa_122 - 8 (h + 2s) kappa_311.
   Moreover

       w (kappa.c_P - kappa.c_u) = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 + 2 kappa_311 F4,

   that is, **w S (1, -1)^T = L F** where rank C = 26. This is M96's identity with g = 0. F5 is absent as before. F4
   stays (kappa_311 != 0 at every orbit), unlike on the face s = 0 (M101).
   - **Proof:** M96's Theorem 1, word for word, once three inputs are re-checked at g = 0 (Sec. 4, T1 and T2):
     - the re-centring identity (RC) and M40's Lemma 1 have no hypothesis on g;
     - Lemma 2 holds at g = 0 for the 6-dimensional free family, including the chain direction k0. Exact on M56's
       Q-model: the level-7 parts of the family are span(d7, e7_1) wherever h s != 0, and dM/de7_1 =
       -84 e_500 (o3_3 + (g - 2h + 2s) P) lives on row 500 alone, at every g;
     - on the six rows with z-exponent >= 2, the functionals that kill A are span(l1..l4) where h s != 0.
     Level: exact pieces plus an argument, unrefereed.
   - **Point tests (exact mod p, M40's engine; CLAIM):** all checks hold at all 25 orbits tested:
     - 14 orbits at p = 101 and 3 at p = 103: M48's stage-9 census hits;
     - 2 orbits at p = 65521: rational jets on h = 7, 11;
     - 6 orbits at points of V (p = 103, 109). There w = 0, so the identity predicts L F = 0 with F != 0, and it holds.
   - **Corrections to the premises:**
     - "[x^5 z] joins the left kernel at g = 0" is false. SB's column -336 g x^5 z vanishes, but the new free
       direction k0 takes over [x^5 z]: the left kernel of A at g = 0 is span(l1..l5) at all 25 orbits. Either way
       it does not matter, because kappa_500 = 0.
     - No model without g-pivots (I83's chart) is needed. The Q-model's identities and M40's engine at numeric
       (h, 0, s) suffice.
2. **What it localises Z_0 to: Z_0 ⊂ V ∪ P, no rank assumption** (the g = 0 analogue of 2755f7f2).
   - V = {e3_3 = 0} is a finite subset of the (AX0) curve.
   - P = {c_P - c_u in col C} is two conditions on a curve, inside H^0 = {rank S <= 1}. It is expected empty, and no
     tested orbit lies in it.
   - On V ∪ P, L F = 0. So Z_0 is two further conditions on the finite set V (plus P).
   - That is the reason the `[1]` was to be expected: a margin of 2 on a finite set, as on E_T (M96 Corollary 4). It
     is not a proof.
   - **Census of V** (h-lines, every h in F_p, s over the closure; CLAIM): points with h in F_p at p = 103 (one ± pair)
     and p = 109 (two pairs), none at p = 101, 107, 113, 127, 131. F1..F4 are non-zero at all six points.
   - Z_0 itself is now `[1]` at 65521 and 65519 (M97, ended 14:09, CLAIM), so the rule decides nothing new mod p.
   - What it adds is a reason, and a possible route to a characteristic-0 statement through two zero-dimensional
     sets (Sec. 6, idea for the orchestrator).
3. **U37 is explained, and not by the closure of "v in Pi" at the (AX0) jet itself.** That closure fails at class-1
   ends, because the escape shifts S by a finite amount. The jet tends to y0 + (c'/g) k0 + t k1 with
   t = -30 c'/kappa_6:
   - the k0 part moves M only on row 500, which C contains, so S does not see it (exact);
   - the k1 shift moves M outside Z (exact).
   So S along the arc tends to S(y0 + t k1), not to S(y0). The ends come in two kinds (numerical, float64, four
   ends):
   - (1, -1) in ker S(y0 + t k1) with w(y0) != 0: 52560-, 29225+. The minimiser of |S (1, -1)| is t/t_pred = 0.9992
     and 1.0004, with residual -> 0 like g; at t = 0 the residual is 0.98 and 0.73.
   - w(y0) = 0, i.e. **y0 in V**, with v -> 0 like g along the arc: 50437- and 73837-. These are the two certified
     jets where M97 found q + 4hs ~ 1e-5. Those values are O(g) values at the arc points used.
   The rest of U37:
   - "q + 4hs -> 0 at every (AX0) jet" is refuted. At M97's 14 certified ends |q + 4hs| ranges from 1e-5 to 0.34, and
     the mod-101 census found q + 4hs != 0 at all 57,645 jets.
   - 0.0117 and 0.0076 (52560-, 50437+) are ordinary ends of the first kind.
   - U37's class-2 observation (v -> 0 like g on 75293-, 53478-) is presumably the same dichotomy on class 2 (not
     tested).
   The g = 0 rule of item 1 is a statement about (AX0) jets. It does not constrain S(y0 + t k1), so it is not what
   explains U37.

**Recommendation: no lane; a short referee** (Opus, fresh context, about two hours; Sec. 6). The first test settles
I85 (the rule holds on g = 0, and its proof is M96's with three re-checked inputs) and U37 (two kinds of class-1
ends). Neither should be carried over as open.

## 1. Closest earlier attempts

- **M96** (`swarm/M96/theorem.md`, `result.md` Sec. 7 N1; REVIEW verdict 13, "For the orchestrator"): the rule on
  h g s != 0 (6cde18ab, 75e0c575, 2755f7f2). N1 predicted the g = 0 form and named two gaps: (LK) at g = 0, and the
  free family at g = 0. It was not computed. The referee proposed U37's closure argument "(1, -1) in Pi at the
  certified jets", as a heuristic lead with the warning "the model's g-pivots may break the hypothesis".
- **M97** (prior check and target lane, ended 14:09; `PRIOR_ART.md`, `result.md`, `NOTES.md`): Z_0 is `[1]` at
  65521 and 65519 (CLAIM). Its prior check (item 3b) found, at M48's 14 jets mod 101: w != 0, rank C = 26, dim Pi = 0,
  and (1, -1) not in Pi, also at a random point of the free family. It also found that the closure argument does not
  apply to class-1 ends (unbounded jet; S has rank 2 at 52560-, 29225+ for every e7_1, from M94's `ax0_odd.txt`). Its
  U35 identities (exact mod 2 primes) give k0's column at g = 0: [x^5 z] = (7/5) kappa_6, and zero on the rows that
  F1..F4 read. At 14 certified ends it found q + 4hs from 1e-5 to 0.34 (`runs/ax0_qcheck.txt`; its U-b, "data for
  M103"). V was never computed: "core + (q + 4hs)" exceeded 3 GB locally, and V "would only matter if Z_0 were
  non-empty".
- **M101** (prior check, the face s = 0; `swarm/M101/PRIOR_ART.md`): the same question on s = 0. There the identity
  holds with F4 and F5 absent (q S (1, -1)^T = L' F'). Its method (re-check M96's Lemma 2 by exact column identities,
  then point tests through m96lib) is the one used here.
- **M94** (`theorem.md`, `ax0_odd.py`, `ax0_odd.txt`, REVIEW verdicts 1-11): the shear chain k0, k1 (68342c39), the
  escape (0d44ccda), the two classes of ends (b5b9aa4b). `ax0_odd.txt` shows the two matrices that item 3 above
  separates: S along the arc 52560- has singular values (2.3e-4, 1e-16) with |S v| / (|S||v|) ~ 1e-12, while at the
  (AX0) jet S has (5.1e-5, 1.5e-5) with residual 0.98 for every e7_1. It was recorded, not explained.
- **M48, M34**: the (AX0) census (14 hits mod 101, 3 mod 103) and the normal form. Not about S.

## 2. What is new

- The g = 0 identity, checked at 25 orbits, 6 of them on V (where it is a non-trivial prediction, L F = 0).
- The exact facts behind Lemma 2 at g = 0: dM/de7_1 lies on row 500 alone, at every g; and the family's level-7 part
  at g = 0 is span(d7, e7_1) where h s != 0.
- The localisation Z_0 ⊂ V ∪ P, the first points of V (mod 103, 109), and the counting reason for the `[1]`.
- For U37: the limit S∞ = S(y0 + t k1) along class-1 arcs (exact ingredients: dM/de7_1 in Z, dM/dk1 not), and the
  dichotomy of ends with V-ends identified at 50437- and 73837-.
- Not new: the mechanism (M40, M63, M96). Z_0 mod p (M97). The chain and the classes (M94). M101's method.

## 3. Expected failure mode

For I85 as posed: none left. The likeliest weak points are for the referee:
- **One engine** for the point tests (M40's, through m63lib and m96lib, as in M96 and M101).
- **The c >= 2 step of the proof.** It rests on two things: 584ee5f0's K and X0 columns (1680 h z^2, 2240 h s z^3,
  no g), read at g = 0; and l1..l4 killing A at g = 0, which M97 shows as polynomial identities mod 7 primes but not
  over Q.
- **Jets with kappa_6 = 0** are untested: the fibres are positive-dimensional there. The proof does not use kappa_6.
- For U37: float64 on four ends; c' taken as g e7_1 at the last point; the V-end condition S∞ (w', s - w')^T = 0 not
  tested; class 2 not tested.

## 4. Cheapest decisive first test: what was run (13:50-14:20)

Tools, used read-only:
- M56's Q-model (sha256 9176e3015d386a79);
- M40's engine through M63's `m63lib` and M96's `m96lib`, unchanged; the slice at (h, 0, s) is built in
  `g0_cramer.py` with the guard kappa_6 != 0;
- M97's `z0_build.py` and `z0lib.py` (pickles in `swarm/M103/scratch/`, git-ignored, regenerated in 36 s each);
- M94's `ax0_odd.py` and `ax0test.py`, M81's tracker, M79's Model56.

- **T1. Exact column facts at g = 0** (`prior/g0_columns.py` -> `g0_columns.txt`; sympy over Q on the Q-model, 10 s):
  - (b) dM/de7_1 = {500: o3_3 -84, P -84 (g - 2h + 2s)} at every g, on row 500 only, so in Z. k0 = e7_1 -
    (6 e3_3 + 3h^2) e8_3 moves M by exactly this, because dM/de8_3 = 0.
  - (c) M96's D along d7 is in Z at g = 0.
  - (d) A k0 = 0 at g = 0 on every even row of stages 8, 9 (68342c39 (b), re-read).
  - (e) The level-7 parts of the family directions (stage-8 rows killed, stage-9 rows in the image of the level-8
    block) form span(d7, e7_1) at g = 0, and span(d7) at general g. The maximal minors include c h s, so this holds
    wherever h s != 0. The level-8 block keeps rank 3.
  - (f) For U37: M is affine in e6_2. dM/dk1 at g = 0 has entries on rows 8:400, 9:311, 9:302, outside Z.
  - Exit 0.
- **T2. The identity at points** (`prior/g0_cramer.py`; exact mod p). Checks at every orbit:
  - (a) kappa on Z, and the kappa_302 relation;
  - (b) phi = kappa^T R kills A, and phi(b) = w (kappa.c_P - kappa.c_u);
  - (c) w S (1, -1)^T = L F;
  - (d) K, S and rank M are the same at e7_1 = t, at e7_4 = t and at a random family point;
  - (e) the left kernel of A at g = 0;
  - (f) w = -2 e3_3.

  Outputs: `g0_cramer_p101.txt` (14 orbits), `g0_cramer_p103.txt` (3), `g0_cramer_p65521.txt` (2),
  `g0_cramer_V_p103.txt` (2 points of V), `g0_cramer_V_p109.txt` (4 points of V).

  Results:
  - All checks hold at all 25 orbits, with rank C = 26, dim K = 2, rank M = 28, rank S = 2 and rank L = 2.
  - The free set at g = 0 is {e7_1, e7_4, e8_0, e8_2, e8_5, e8_6}.
  - The left kernel of A is span(l1..l5) (dimension 5), and e_[x^5 z] is not in it.
  - kappa_311 != 0.
  - (1, -1) is not in Pi at any orbit.
- **T3. V** (`prior/v_census.py` -> `v_census_p{101,103,107,109,113,127,131}.txt`; CLAIM). This is M97's core at
  hh = h0 with e3_3 = 0, s over the closure, and the guards s, kappa_6. Each line takes 0.3-0.7 s. Points of V with
  rational h:
  - p = 103: (28, 76), (75, 27);
  - p = 109: (8, 30), (11, 41), (98, 68), (101, 79);
  - p = 101, 107, 113, 127, 131: none.
  F1..F4 are non-zero at all six. The same script with `--full` (the whole curve on a line) found the two jets at
  65521: `full_line_p65521_h3.txt`, `full_line_p65521_h5-13.txt`.
- **T4. U37 at four class-1 ends** (`prior/u37_k1.py` -> `u37_k1_ends.txt`; float64, numerical). At each arc point
  with |g| from 1e-3 to 1e-5:
  - the (AX0) jet y1 next to it;
  - c' ~ g e7_1, kappa_6(y1), t_pred = -30 c'/kappa_6;
  - the arc point minus y1 in e6_2, e7_2, compared with t_pred k1;
  - |S(y1 + t k1)(1, -1)| / (|S||(1, -1)|) over t, at g = 0.

  | end | q+4hs at y1 | arc - y1 vs t_pred k1 (last point) | argmin t / t_pred (by g) | min residual (by g) | residual at t = 0 |
  |---|---|---|---|---|---|
  | 52560- | 0.0117 | e6_2 1.6125 vs 1.6131 | 0.939, 0.986, 0.995, 0.9986, 0.9992 | 4.8e-2 .. 9.6e-4 | 0.98 |
  | 29225+ | 0.0170 | e6_2 -121.794 vs -121.806 | 1.046, 1.014, 1.004, 1.0012, 1.0004 | 1.4e-1 .. 1.9e-3 | 0.73 |
  | 50437- | -1.0e-5 | e6_2 -56.24 vs -56.59 | no minimum (residual >= 0.41) | - | 0.98 |
  | 73837- | 2.8e-5 | e6_2 17.319 vs 17.315 | no minimum (residual >= 0.96) | - | 1.00 |

  At 50437- and 73837-, v/g is constant along the arc:
  - 73837-: (-0.1145, -0.1958), (-0.1128, -0.1938), (-0.1123, -0.1932) at g = 9.9e-4, 2.7e-4, 9.3e-5;
  - 50437-: (-0.565, 0.040), (-0.581, 0.055) at g = -1.1e-3, -4.2e-4.
  At 73837-, w(y1) = 3.0e-4, 8.1e-5, 2.8e-5 falls like g. These are ends at V. At the other two ends, (1, -1) lies in
  the kernel of the shifted S in the limit.

What would change the reading:
- a referee finding that M40's engine at g = 0 is not the reduction of the Q-model (M97 checked the curve against
  model J, and F1..F4 against jetF at 14 real jets);
- an orbit with rank C < 26 on the curve, where the 2 x 2 form needs care (the general form needs no rank).

## 5. Required reading (for the referee)

- **Facts** (`swarm/sw facts show <id>`): 6cde18ab, 75e0c575, 2755f7f2, f306189d, 584ee5f0, d23b8cb5, 176699ef,
  68342c39, 0d44ccda, b5b9aa4b.
- **Files:**
  - `swarm/M96/theorem.md` Sec. 0-4, `swarm/M96/q2_exact.py`, `swarm/M96/REVIEW.md` verdict 13 and "For the
    orchestrator";
  - `swarm/M101/PRIOR_ART.md` (the s = 0 analogue);
  - `swarm/M97/PRIOR_ART.md` (first test, item 3b), `swarm/M97/result.md` Sec. 0, 9 (U-b), `swarm/M97/NOTES.md`
    (U35 identities);
  - `swarm/M94/theorem.md` Sec. 1-3, `swarm/M94/ax0_odd.txt`;
  - this file and `prior/`.
- **Knowledge:** K45, K71, K91.

## 6. Recommendation

**Do not launch a lane for I85 or U37.** The first test answers both:
- I85: the rule holds on g = 0, and its proof is M96's with three inputs re-checked, two of them exact here;
- the localisation is Z_0 ⊂ V ∪ P;
- U37: two kinds of class-1 ends, the escape's k1-shift moving S.
Z_0 itself is `[1]` mod two primes (M97), so the rule decides nothing new mod p. Neither I85 nor U37 should be
carried over as open: I85 "answered", U37 "explained (numerical)", both pointing here.

**Short referee (Opus, fresh context, about two hours):**
1. Rerun `g0_columns.py` (exact) and read Lemma 2 at g = 0 from it. Candidate: a note on 75e0c575, "Lemma 2 at g = 0,
   with k0".
2. Read Theorem 1's proof at g = 0 (Answer item 1; M96 Sec. 3 with (RC) at g = 0, Lemma 2 at g = 0, and the c >= 2
   step from 584ee5f0 and M97's U35/l1..l4 identities). If possible, check that l1..l4 kill A at g = 0 over Q with an
   independent engine (the M96 referee's `review/ref_identity.py`, adapted to g = 0, at one point).
   Candidate: a new fact under "Q2: E_T": "the Cramer rule on the wall g = 0", exact or accepted in outline, with the
   corollary Z_0 ⊂ V ∪ P.
3. Rerun `g0_cramer.py` at a few points (CLAIM; one engine).
4. Rerun `u37_k1.py` on one end, and read Answer item 3. Candidate: a note on b5b9aa4b (the two kinds of class-1
   ends; S∞ = S(y0 + t k1)), numerical.
5. `rounds/R11/IDEAS.md`: I85 "answered", U37 "explained", with pointers here. The idea below goes in only if the
   user wants it.

**An idea for the orchestrator (not a task; the user's choice): Z_0 in characteristic 0 through V ∪ P.**
- By item 2, Z_0 over Q reduces to two zero-dimensional questions: F (or F1, F2) has no zero on the finite set V,
  and P (inside H^0, expected empty) contains no point of Z_0.
- If both are shown over Q, Z_0 holds over Q. By M97's implication (unrefereed) this gives (AX0)(i) at stage 10 on
  h s g_1 != 0 exactly in M40's model, which is an input of Theorem A0.
- The two-parameter plane route to that statement is beyond current tools (M97 result Sec. 7 item 4; K23, K63, K84).
- First test (a cluster hour): the size of V. Run "core + e3_3 = 0 + guards" at 65521 in the weighted x2 form (M97's
  Z0W driver), in solve mode or with -e for an eliminant in h. A few hundred to a few thousand points would make a
  rational parametrisation over Q plausible.
- P needs M40's odd system at g = 0 in polynomial form: an odd core at g = 0 (as M70's at g != 0), which nobody has.
- Kind if launched: a target lane (deliverable: V over Q with F checked on it, and P handled; or the measured size
  that rules it out), on Opus (pipeline, cluster, certificates). Its risk is K23: a V of thousands of points with large
  coefficients would make the step over Q as heavy as the plane.

**What the brief changed against the question.**
- Answered rather than briefed. The question "does S v = L F extend to g = 0" is settled by the test plus a proof
  that re-uses M96's.
- Two premises corrected:
  - "[x^5 z] joins the left kernel at g = 0" is false: k0 replaces SB on that row. It is irrelevant either way;
  - "Lemma 2 needs I83's chain chart" is false: Q-model identities suffice.
- U37's candidate explanation ("(1, -1) in Pi at the certified jets") is replaced. The right limit object is the
  shifted jet y0 + t k1, and the small q + 4hs marks ends at V.
- "Does it explain the `[1]`": only as a count (margin 2 on a finite set). The `[1]` arrived meanwhile (M97).
- Added: the characteristic-0 idea above, as the one thing the rule could still do for Z_0.

**Usage.** 13:47-14:24 wall. Computation through `swarm/sw run M103` on cores 4-7, at most two runs at a time:
- the exact column script (five runs, each under 20 s);
- point tests (about ten runs, 10-80 s, about 0.9 GB each);
- 7 pickle builds with M97's `z0_build.py` (p = 103-137; 36 s, about 1 GB each);
- V censuses at 7 primes (35-75 s each);
- 5 full h-lines at 65521 (75-85 s, up to 5 GB);
- the U37 tracker run (about 6 min).
About 40 core-minutes in all. No cluster job, no commit.
