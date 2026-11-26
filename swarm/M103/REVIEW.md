Last updated 2026-11-26 15:26 by the short referee of M103 (Claude Opus 5.5)

# M103 review: the Cramer rule on the wall g = 0 (R11 I85, U37), prior-art check without a lane

Refereed: `PRIOR_ART.md` (Answer items 1-3, Sec. 3-4, Sec. 6), `MISSION.md` (the brief for this referee) and `prior/`.
The user decided on 26 Nov that no lane is launched. Evidence words: `rules/COMMON.md`. My scripts and logs:
`review/`. Every run went through `swarm/sw run M103` on cores 0-3, at most two at a time.

Summary: the check's runs reproduce. Its proof stands, and the step it marked weak now has an independent check over
Q. The weak step says that on the six stage-10 rows with z-exponent >= 2 the functionals killing A at g = 0 are
span(l1..l4). I checked it, and the other g = 0 inputs of M96's proof, with two engines written from the definitions
(the M63 and M96 referees' engines, with the 2-jet put on the wall). These checks are coordinate-free and exact over
Q, and they use no M40 engine and no Q-model. So the rule w S (1, -1)^T = L F holds at every invariant stage-9 jet
over (h, 0, s) with h s != 0, and Z_0 lies in V cup P (proved, exact as a level; new fact 53994033). My own point
tests at 8 orbits (4 primes, 3 of them on V) agree. The U37 reading holds numerically at four ends. A basis-free test
also checks the V-end condition, which the check had left open. Overstatements: Errors 1-4 (two are scope notes).

## Verdicts

1. **Lemma 2 at g = 0** (Answer item 1, T1 (b), (c), (e)). For s != 0 and g = 0: the free family of invariant
   stage-9 jets with fixed levels <= 6 has dimension 6. Its level-7 parts are span(d7, e7_1) where h s != 0, and the
   new direction k0 = e7_1 - (6 e3_3 + 3 h^2) e8_3 moves M only on row 500. Hence Z lies in col C, and K(y), kappa^T M
   and Pi(y) are constant on the family. **ACCEPTED (exact; two engines).**
   - Rerun of `prior/g0_columns.py` (8 s): output identical to `prior/g0_columns.txt` (`review/reruns.txt`). On the
     Q-model: dM/de7_1 = {500: o3_3 -84, Pp -84 (g - 2h + 2s)} at every g. dM/de8_k = 0 except k = 6 (z-free rows).
     D along d7 lies in Z at g = 0. Every stage-8 and stage-9 even row is killed by k0 at g = 0. The level-7 parts of
     the family form span(d7, e7_1), with maximal minors c h s, c h^2 s, c h s^2.
   - Second engine, family (`review/ref_g0_cge2.py` (F7), (F8), `.txt`, 1.2 s). This is the M63 referee's engine with
     u12 = h, u21 = 2s - h; the 3-jet a0..a3 and the 4-jet c0..c4 are symbolic. The level-7 invariant kernel is
     6-dimensional. Its stage-8 columns have rank 2 (constant minor 256). On the stage-8 kernel, which has a polynomial
     basis with minor 15, the z-type stage-9 rows have rank 2 (minor -4838400 h s). X7 = (2h+s) g(Im zeta^7) - s
     s(Re zeta^7) and the stream s(x^7) satisfy both conditions identically. So the level-7 parts are exactly
     span(X7, s(x^7)) where h s != 0. At level 8, T_9 has constant rank 3, and G, SH, SB, K span its kernel.
   - Second engine, the odd system (`review/ref_g0_dM.py`, `.txt`, 0.1 s; the M96 referee's engine). s(x^7),
     completed through level 8, has no odd derivative on stage 8 or on any z-type row of stage 9, at every g. On row
     500 it gives P: -1176 h + 588 g + 1176 s and b3: 588, which is -7 times the Q-model's dM/de7_1 entry by entry. So
     e7_1 is -(1/7) s(x^7) here. Its even z-type stage-9 column is -210 g x^4 z, so it joins the family exactly at
     g = 0. Two controls reproduce ref_lemma1's (T3).
   - With (T1), (T2) of 75e0c575 (polynomial identities, s != 0), Lemma 2 (i)-(iii) follow as in M96 Sec. 2.
2. **The z-exponent >= 2 step at g = 0** (Answer item 1, third bullet; the check's own weak point). Where h s != 0,
   the linear functionals on the six rows [x z^5], [x y z^4], [x^3 z^3], [x y^2 z^3], [x^3 y z^2], [x y^3 z^2] that
   vanish on A at g = 0 are exactly span(l1, l2, l3, l4). **ACCEPTED (exact over Q; an engine independent of M40's).**
   - The check rested this on 584ee5f0's K and X0 columns read at g = 0, and on M97's identities mod p for l1..l4
     killing A. `review/ref_g0_cge2.py` (A) computes the stage-10 columns of all six family directions at g = 0 over Q,
     identically in (h, s, 3-jet, 4-jet). The directions are G, SH, SB, K, X0 (X7 completed) and K0 (s(x^7)
     completed, its z-free stage-9 rows killed by a level-8 stream).
   - l1, l2, l3, l4 kill all six columns identically. On the six rows the columns have rank 2, with the minor
     (rows 312, 303; columns K, X0) = 15052800 h^2 s. So the annihilator is the 4-dimensional span(l1..l4) where
     h s != 0.
   - The level-9 columns are z-free (d23b8cb5 (a), every g). No z-type entry depends on the 4-jet.
   - The completion of K0 does not matter. Two completions differ by level-8 family directions, and l1..l4 kill those.
   - By-product: dF_i . k0 = 0 at g = 0 for i = 1..4 (and for l5), over Q. This is the order-g^0 part of U35's
     identities (13108f34; their O(g) part stays mod p).
3. **Theorem 1 on the wall g = 0, and the localisation** (Answer items 1-2). Let y be an invariant stage-9 jet over
   (h, 0, s) with h s != 0; no kappa_6 or rank hypothesis. Let w = q + 4hs = -2 e3_3 (176699ef: q = -2 e3_3 - 4hs).
   Then every kappa in K(y) satisfies kappa_500 = kappa_320 = kappa_140 = 0, kappa_311 = kappa_131, kappa_302 =
   3 kappa_122 - 8 (h + 2s) kappa_311 and w (kappa.c_P - kappa.c_u) = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122
   F3 + 2 kappa_311 F4. So F1 = ... = F4 = 0 forces w = 0 or (1, -1) in Pi(y): Z_0 lies in V cup P.
   **ACCEPTED (proved; exact as a level, computer-assisted as M96's Theorem 1).**
   - I read M96 `theorem.md` Sec. 2-3 line by line against g = 0. (RC) is d23b8cb5 (b), stated for all (h, g, s),
     with M40 Lemma 1, whose proof has (h, g, s) symbolic and no condition on g (`swarm/M40/theorem.md` Sec. 1). Lemma
     2 is verdict 1. (LK) is used only on the six z^>=2 rows: phi = kappa^T R has no z^1 entries because kappa_500 =
     kappa_320 = kappa_140 = 0. Verdict 2 is exactly that input. The coefficient comparison is unchanged, and so is
     F5's absence.
   - The corollary needs no rank: w (kappa.(c_P - c_u)) = 0 for all kappa means w = 0 or c_P - c_u in col C.
   - In the engine, q = -4hs - 2 a3 at g = 0, the same form as 176699ef's.
   - Footing: M40's model (M96 Sec. 6). Outside its scope: the 2 x 2 form needs rank C = 26 (observed).
4. **Point tests** (T2: 25 orbits mod 101, 103, 109, 65521, six on V). The identity, kappa on Z, kappa_302, kappa^T R
   A = 0, constancy on the family, w = -2 e3_3, left kernel of A = span(l1..l5). **CLAIM (exact mod p, one jet
   engine), consistent with verdicts 1-3.**
   - My own code (`review/ref_g0_identity.py`, `.txt`, 31-43 s a block): M40's engine through m63lib with its own
     kappa_6-guarded slice; my linear algebra (flint), with (RC) solved; no m96lib and no g0_cramer.py. I tested 8
     orbits: M48's hits 91:1, 43:10, 50:16 mod 101 and 56:3 mod 103; the V points 28:76 mod 103 and 8:30, 101:79 mod
     109; 7:61865 mod 65521. All hold.
   - At the three V points, L F = (0, 0) with F1..F4 all non-zero. That is a genuine two-condition test of (RC).
   - rank C = 26, rank M = 28, rank S = rank L = 2, and S (1, -1)^T != 0 at all 8 orbits.
5. **Corrections of the question's premises** (Answer item 1).
   - (a) "[x^5 z] joins the left kernel of A at g = 0" is false where kappa_6 != 0. **ACCEPTED (exact).** Over Q
     (`ref_g0_cge2.txt` (x)), K0's only z-type entry is [x^5 z] = 1176 (3 a0 - a2 + 2 (h - s) a3 + h^2 (h - s)). This
     has the form of kappa_6 (68342c39), and -(1/7) of it is M97's (7/5) kappa_6 for k0. l5 (Omega at g = 0) kills all
     six columns. The minor (rows 501, 312, 303, 141; columns K0, K, X0, G) is c h^2 s^2 times that form. So the left
     kernel of A at g = 0 is span(l1..l5) exactly where h s kappa_6 != 0. At kappa_6 = 0, e_[x^5 z] does join it.
   - (b) "I83's chart is needed": false. **ACCEPTED.** Nothing above uses a chart without g-pivots.
6. **V** (Answer item 2, T3). Census mod 101-131 on all h-lines: points with h in F_p only mod 103 (28:76, 75:27) and
   109 (8:30, 11:41, 98:68, 101:79), with F1..F4 non-zero at all six. **CLAIM (census).**
   - My rerun mod 103 (39 s) is identical line by line (`review/reruns.txt`).
   - "V is finite" is CLAIM. The (AX0) curve is finite over each h (2311 points), so it has no vertical component. A
     component inside V would meet almost every h-line, and the 100 lines mod 101 are all empty of V.
7. **P and the reading of M97's `[1]`** (Answer item 2). P is expected empty: no tested orbit (25 + 8) lies in it.
   On V cup P, Z_0 is two conditions on a finite set, so the `[1]` was to be expected. **Heuristic; accepted as
   heuristic.** It is not a proof, as the check says.
8. **U37: two kinds of class-1 ends** (Answer item 3, T4). Along class-1 arcs, S tends to S(y0 + t k1), t = -30
   c'/kappa_6. The ends are of two kinds: (1, -1) in the kernel of the limit with w(y0) != 0, or y0 in V with v -> 0
   like g. M97's q + 4hs ~ 1e-5 at 50437- and 73837- are V-ends. **ACCEPTED as numerical (float64).**
   - Rerun of `prior/u37_k1.py` at 52560- and 73837- (10 s): identical (`review/reruns.txt`).
   - My test (`review/ref_u37_pi.py`, `.txt`) uses a basis-free observable: the right kernel of S, which is Pi. At
     each arc point I compare Pi of S_inf = S(y1 + t_pred k1) at g = 0 with Pi along the arc, which is v.
   - First kind: at 52560- the angle between them falls 0.60 -> 0.018 degrees for |g| 1e-3 -> 1.7e-5. At 29225+ it
     falls 26 -> 0.25 degrees for |g| 1e-3 -> 9.6e-6. Both tend to (1, -1).
   - V-ends: at 73837- the angle falls 0.051 -> 0.0048 degrees for |g| 9.9e-4 -> 9.3e-5, and S_inf's small singular
     value falls 2.3e-6 -> 2.0e-7. The common direction is lim v/g = (-0.112, -0.193), 75 degrees from (1, -1). So the
     V-end condition S_inf (w', s - w')^T = 0, untested by the check, holds there. At 50437- it falls 18.6 -> 6.8
     degrees for |g| 1.1e-3 -> 4.2e-4 (two points only; slow but linear in g).
   - Not tested: 50437+ (M94's Newton for its (AX0) jet fails from the arc points; Errors 4) and U37's class-2 part.
9. **"q + 4hs -> 0 at every (AX0) jet" refuted** (Answer item 3). **ACCEPTED (numerical; census CLAIM).**
   |q + 4hs| ranges from 1.0e-5 to 0.34 at M97's 14 certified (AX0) jets (`swarm/M97/runs/ax0_qcheck.txt`), and it
   is non-zero at all 57,645 jets of M97's census mod 101.
10. **Recommendation** (no lane; I85 answered, U37 explained). Agreed. The rule decides nothing new mod p, because
    Z_0 is `[1]` at two primes. Its one further use is the characteristic-0 route (R11 I92).

## Errors and overstatements

1. `PRIOR_ART.md` Answer item 2, "V = {e3_3 = 0} is a finite subset of the (AX0) curve": stated without a level. It
   is CLAIM (verdict 6).
2. `prior/g0_columns.py` (e), the printed note "(a monomial c h^k means: the family is span(d7, e7_1) exactly where
   h != 0)". The minors it finds are c h s, c h^2 s, c h s^2, so the claim holds where h s != 0. `PRIOR_ART.md` says
   it right. Cosmetic.
3. `PRIOR_ART.md` Answer item 1, "Corrections": the premise "[x^5 z] joins the left kernel" is false only where
   kappa_6 != 0. At kappa_6 = 0, which is inside the rule's scope but outside Z_0's, it is true (verdict 5 (a)). It
   does not matter for the rule.
4. `PRIOR_ART.md` Answer item 3, "0.0117 and 0.0076 (52560-, 50437+) are ordinary ends of the first kind": 52560- is
   tested, 50437+ is not (it is not among T4's four ends, and my Newton for its (AX0) jet fails). By size it is not a
   V-end, but its kind is not tested.

## Graph changes

- New fact **53994033** "Cramer rule on the wall g = 0; Z_0 lies in V cup P (M103)" (lemma, group Q2 invariant jets,
  proved). It has two evidence entries: exact | ACCEPTED (verdicts 1-3) and CLAIM point tests (verdict 4).
- Notes rewritten or added (no status change):
  - **6cde18ab** (Stratified Cramer rule): the "on g = 0 a prediction" sentence is replaced by a pointer to 53994033.
  - **75e0c575** (free family through Z): a note on g = 0. The family has six members, k0 moves M on row 500 only,
    and Lemma 2 holds where h s != 0 (two engines).
  - **98b7cf3a** (Z_0): Z_0 lies in V cup P; V's census.
  - **b5b9aa4b** (two kinds of ends): the U37 reading of class-1 ends (verdict 8).
  - **13108f34** (U35): the order-g^0 part for F1..F5 holds over Q (verdict 2). The O(g) terms stay mod p.
- `swarm/sw facts check` passes: 0 errors. One warning remains, on 0e3b3ff8, which is older and outside this review.

## Knowledge changes

- **K45** (`knowledge/methods.md`; index line). Scope gains the g = 0 case: six members, k0 takes [x^5 z], and Pi is
  constant where h s != 0. It also gains the method for a new wall: re-check three inputs with the two definition
  engines, with the 2-jet set on the wall (seconds, over Q). Evidence and Source are extended.
- **K71** (`knowledge/mathematics.md`; index line): one clause in Scope, plus Evidence and Source. On g = 0 the
  identity reads w S (1, -1)^T = L F, so common zeros of F1..F4 lie in V cup P.
- **K91** (`knowledge/mathematics.md`; index line): one sentence in the pitfall, plus Source. For the odd sector, the
  reference object at a class-1 end is y0 + t k1, not y0.
- `knowledge/attempts.md`: one line under (AX)(i) (M103).
- `knowledge/review_log.md`: a section for this review.
- `rounds/R11/IDEAS.md`: I85 and U37 states rewritten, I92 new, I82 (d) points to I92.

## Ideas and unexplained observations

- **I85**: answered (verdicts 1-3, 5). Not to be carried over.
- **U37**: explained for the (AX0) / class-1 part (verdicts 8-9, numerical). The class-2 part (v -> 0 like g on
  75293-, 53478-) is untested, but it bears on no goal: F5's pole decides (i) at class-2 ends (d6cc5cff). Not to be
  carried over.
- **I92** (new, the check's optional idea): Z_0 in characteristic 0 through V and P. It bears on the edge g -> 0 of
  (AX)(i) (319e2825 assumes Z_0) and on (AX0)(i). Risk: K23. V may have thousands of points with large coefficients,
  and P needs an odd core at g = 0 that nobody has. I82 (d) points to it.

## Open ends

- No cluster request. The smallest next step is I92's first test: deg V at 65521 (one cluster hour, M97's Z0W form).
- Not checked here: the rule at rank C < 26 jets beyond the general form; class-2 ends (U37); 50437+.

Usage: 15:01-15:26 wall. Runs, all through `swarm/sw run M103` on cores 0-3, at most two at a time:
- 2 exact scripts over Q, seconds each;
- 4 point-test blocks of 31-43 s, run twice (about 0.9 GB each);
- the U37 rerun and my Pi test (10 s each block);
- 1 census rerun (39 s).

About 8 core-minutes. No cluster job, no commit.
