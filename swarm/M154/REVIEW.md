# M154 REVIEW: the sub-wall node, the wall at h_F = 0, and the surfaces at h_F = 0 (X89-b)

Referee: Claude Opus 5.5, 2026-12-07, from 10:20; cores 0-5 and 12-15, under 1 GB.

**What I read:** `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `subwall.md`, `NOTES.md`, `lane/table_draft.md`,
`lane/second/README.md`, and the brief writer's first test (`brief/`, all scripts).

**Sources checked:**
- X83 `wall.md`, `tree.md`;
- X78 `regular_center.md`, `regular_check.txt`, and REVIEW l. 1475-1577 (the by-products at h_F = 0);
- X84 REVIEW l. 69-86;
- X75 REVIEW l. 481-492;
- M142 REVIEW l. 36-40;
- M144 REVIEW verdict 5;
- X89 REVIEW verdicts 1 and 6;
- graph facts [30ee138c], [0e11e0c0], [a5f03b8f], [0d12eb98], [b400eeac], [1acb4528], [c398917b], [866bc8b6],
  [5d4db2d5], [a6f912ca], [4033d044].

A sub-agent of mine did the reading check of the node list, the ledger and §2.4, with file:line evidence. I
spot-checked its key lines myself (X84 REVIEW l. 71-72 and 82-86; X78 REVIEW l. 1492 and 1573-1577; X75 REVIEW
l. 489-492; M144 REVIEW l. 94-107).

**Headline.** Both CLAIM nodes hold. I re-derived each decisive step in my own engine, independent from the equations
on:
- the engine reads only the statement's files `swarm/M146/attach/rows/rows_jet.txt` and `field.txt`;
- it uses its own dictionary to the wall chart and its own code;
- it shares no code with `own_engine.py` or `lane/second/chart_engine.py`;
- it does its own precision accounting.

The sub-wall theorem (`subwall.md`) and the wall w = 1 at h_F = 0 (the first test) are **ACCEPTED (exact)**. The
composition "no surface of the statement at h_F = 0" (X89-b) is **ACCEPTED**, once one missing sentence on constant t
is added. So **(T) at h_F = 0 [30ee138c] is proved**. (D) follows only at the grade of its link M144 REVIEW verdict
5: **accepted in outline**.

## Reruns and own checks

My scripts and transcripts are in `swarm/M154/review/`. Replay: `swarm/M154/review/run_review.sh`, 65 s in all.

| What | Command / file | Time | Result |
|---|---|---|---|
| First test, whole chain, in an isolated copy | `review/replay_firsttest.sh` | 45 s | all transcripts identical (`review/replay_compare.txt`) |
| Lane's sub-wall scripts (both engines, supports, faces) | same | (in the 45 s) | identical; `lane/subwall_engine2.txt` differs by one captured harness line |
| Lane fork `lane/second/` | `review/replay_second.sh` | 32 s | identical up to timing lines |
| **Own engine**: dictionary check against `field.txt` (D t, D a) | `review/reng.py` | < 1 s | agrees (`reng_selftest.txt`) |
| Layers of E1, E2, R0..R7 (parity, polynomial in Z) | `review/layers.py` | 1 s | `layers_h.txt` |
| **Sub-wall, own derivation** (Step 1-3, every h_F) | `review/subwall_own.py`, `subwall_own2.py` | 13 s | as in `subwall.md` (`subwall_own*.txt`) |
| **Wall faces at h_F = 0, own** | `review/wall_faces_own.py 0` | 4 s | 13 faces from 10 rows and 3 next-layer combinations |
| Reduced system, own | `review/wall_reduce_own.py` | 3 s | det B^2(B-1)(B-4)/1024; N = F G_0 |
| Moving b, branch F | `review/wall_elim_own.py F` | 2 s | Res_l nonzero, degree 30 after guards |
| Moving b, branch G_0 | `wall_elim_own.py G` | 1 s | double resultant nonzero, degree 500 (366 after guards) |
| Constant b not in {0,1,4} | `wall_elim_own.py const` | < 1 s | l moving: gcd 1; l fixed: gcd b^2 |
| B = 1, 4 | `review/wall_special_own.py` | < 1 s | B = 1: none; B = 4: L = 4X/3, L = 4X |
| Profile strata of the survivors | `review/wall_strata_own.py` | < 1 s | identical to the first test's ideals |
| **First transverse order**, 4 cases | `review/wall_transverse_own.py LAM A` | 9 s each | full column rank 10 for every profile and every beta != 0 |
| Comparison with the first test (after the own derivation) | `review/compare_firsttest.py` | 1 s | N (sign), J, f, E l, E p identical |

## Verdicts

### 1. The sub-wall node (`subwall.md`, Theorem): ACCEPTED (exact)

**Statement.** Let delta != 0 and let the constants be arbitrary (h_F = 0 included). Let S be irreducible and
D-invariant with the rows in I(S), of any dimension. Let nu be a discrete valuation of a finite extension of C(S) with
these properties:
- nu(t) > 0;
- D preserves the valuation ring and its maximal ideal;
- the residue X of x is not in C;
- nu(z) < 0 < nu(t z^2).

Then no such nu exists. At h_F = 0, "X not in C" is the same as X != 0 (dX = -X^2). For curves the hypothesis on X
never holds, so the statement is empty there.

**Check, step by step.**
- **Lemma 1.** I read it line by line. The valuation estimates are right. For an even row only the Z-parity of
  T-layer 1 is used; layers a >= 2 have valuation >= nu(t) > nu(B) whatever their parity. For an odd row no parity
  is used.
  - The parity (F1) is not a finite check. Every row is a polynomial in t = T^2, z = Z/T and the bounded jets, so it
    is invariant under (T, Z) -> (-T, -Z). That proves (F1) at all layers.
  - What Lemma 1 really needs is that each layer is a polynomial in Z, with no 1/Z. This holds:
    - in engine 1, by construction (`lane/supports.txt`);
    - in my engine, for the rows cleared by c^Nc d^Nd (`review/layers_h.txt`).
- **Step 1, own derivation from the statement rows** (`subwall_own2.txt`). The statement has no row W11, so I built
  its face:
  - **Construction.** The odd row E2 (D eta = D_e) has a spin-free face. It is exactly 1/64 of the spin-free face
    f0 of E1 (the A-equation). The combination Z T^-3 E1 - 64 E2 therefore starts at Z^3. Its Z^3 coefficient,
    f1(E1) - 64 g1(E2), is the W11-type face.
  - **Precision.** The face holds at the residue for every w in (0,1). Layer 1 of E2 has Z-degree >= 2 (computed:
    2, 4, 6), and layer 1 of E1 has Z-degree >= 1. So, after division by Z^3, every further term has weight >= w > 0.
  - **The spin-linear face.** W30 (the R1 face) - 35 W11-type - 140 C3 = -(L - 2X)(3L - 4X)/2, with no profile and
    no derivative.
  - **Excluding L = 4X/3.** The spin-free face of R1 - T^2 R2 (the W31 analogue) at L = 4X/3 is -2X(3h - 5X^2)/27,
    which is nonzero.
  - **The trace.** At L = 2X: dP = P(X - P).
- **Step 2.** The stratum ideal from the spin-free parts of E1, R0 and R3..R7 equals `subwall.md`'s, both at h_F = 0
  and at symbolic h_F (`subwall_own.txt`).
- **Step 3.** The linear forms in (n0, n1, B) are those of `subwall.md` (`subwall_own2.txt`):
  - the correspondence is C3 = 8 E1, H30 = (4/3) R0, H40 = 16 R3, equally 16 R7;
  - R3 + (215/12) E1 - (13/24) R0 has B-coefficient -x^2/24, which is Lambda = -(2/3) x^2 B;
  - det(8 E1, (4/3) R0, 16 R3) = -2x^3/9, on both strata.
  - The valuation bookkeeping of Step 3 is correct. That covers mu, the 2 beta t z term, the products, and B times
    elements of m.

**Remark 1.** The identification with X78's first transverse coefficient is right:
- -13/2 · (-38/3) - 93/2 = 215/6;
- `swarm/X78/regular_check.txt` l. 3 gives "parabolic first transverse H4-H3-C3 = -8/3 x^2 Y^2";
- with t Y^2 = B/4, that becomes -2/3 x^2 B.

It is a remark, not used.

**Evidence.** Engine 1 and engine 2 (the lane's own; replayed identical), the fork's chart engine (replayed), and my
own engine from the statement rows. The new mathematics is the precision Lemma 1 together with the observation that
the even rows C3, H30, H40 alone give a 3x3 system at first order in B. It is short and correct.

**What is missing:** nothing for the grade. Wording: see Errors 4 and 5.

### 2. The wall w = 1 at h_F = 0, varying X (brief writer's first test, with `lane/second/`): ACCEPTED (exact)

**Statement.** Let delta != 0 and h_F = 0. There is no D-regular valuation over t = 0 (of any residue dimension and
ramification) with these properties:
- x is bounded with residue X != 0 (so dX = -X^2 != 0 and X is transcendental over the residue constants);
- Z = T z is a unit.

**Own derivation from the statement rows, step by step** (all exact over Q):
1. **The thirteen faces.** These are:
   - the lowest T-layers of E1, E2, R0..R7;
   - the next layers of the three pairs with equal lowest layers: R1 - T^2 R2 (W31), R3 - T^8 R7 and R4 - T^4 R6
     (the odd H41, H43).
2. **The W11 analogue.** E2 - (4B+1)/64 E1 is profile-free. With the R1 face, its determinant in (dL, dP) is
   B^2 (B-1)(B-4)/1024.
3. **Comparison with the first test** (computed only after the own derivation). The scaled field, N and J are those
   of the first test: N up to sign; J, f, E l, E p identical (`compare_firsttest.txt`).
4. **Moving b.** If b = B is not a residue constant, it is transcendental over Q, and two resultants exclude it:
   - on F: Res_l(J|F, EJ|F) is nonzero. Stripped of b, b-1, b-4 it has degree 30, the first test's degree, and is
     irreducible.
   - on G_0: Res_p(Res_l(G_0, EG_0), Res_l(G_0, J)) is nonzero, of degree 500 (366 without guard factors). The first
     test's 530 comes from another normalization of the cleared numerators. Only nonvanishing matters.
5. **Constant b not in {0,1,4}.** Here p = l/2, and 2V - U = 0.
   - If l moves: the gcd of all l-coefficients of N, J and 2V - U is 1.
   - If l is fixed (U + l = 0): the three resultants in l have gcd b^2.
   - Every resultant lies in its ideal, so both cases end in a contradiction.
6. **B = 1 and B = 4** (W11 pivots -3/1024 and -9/256).
   - B = 1: W30 = 3X^2 (l^2 - 2l + 2)/8 kills a moving l, and the fixed-point gcd is 1.
   - B = 4: W30 = W31 = 0, J = -(l-4)(3l-4)(27 l^2 - 144 l + 104)/72, and U + l = -(l-4)(3l-4)/6. So
     L = 4X/3 or L = 4X.
7. **Strata.** The two profile strata are identical to the first test's (`wall_h0_const.out`). In each, three
   profiles are free (omega_G, l_GG, m_GGG).
8. **First transverse order** (`wall_transverse_*.txt`).
   - Setting: l = lam x + n, Z = A + v (A = ±2), P = v1/(A+v) + l/2, D x = -x^2 + beta T Z, and
     mu = min(nu(T), nu(n), nu(v)).
   - Rows: the 13 rows and their D-derivatives, as exact series (26 rows).
   - The base value of every row vanishes identically on the stratum.
   - Columns: T, n0..n3, v0..v4. The 9 non-T columns are free of the profiles and of beta, and have rank 9.
   - For the T column to lie in their span, 62 x-coefficients must vanish. Together with beta y = 1 they generate (1)
     in Q[omega_G, l_GG, m_GGG, beta, y].
   - So the rank is full (10) for every profile value and every beta != 0, for both survivors and both signs of A.
     A 10x10 minor is then a nonzero polynomial in x, a unit at X. Cramer gives every column modulo 2 mu, against
     the definition of mu.

**Scope.** The eliminations are polynomial identities, and the argument uses only that X and b (when moving) are not
residue constants. So it holds at every residue dimension, not only for surfaces. Constant b is placed in the field of
residue constants, which may be larger than C.

**Evidence.** Three derivations of the faces:
- the brief's engine 1 (raw rows);
- the fork's chart engine (statement rows);
- the referee's engine (statement rows; own dictionary and code).

There are three elimination routes: resultants (first test), Gröbner bases over Q(b) (fork), and the referee's own
resultants on his own polynomials. All replays are identical.

**What is missing:** nothing for the grade. The transcripts the brief and the fork cite are not in git (Error 1).

### 3. "No surface of the statement at h_F = 0" (X89-b; `result.md` §5): ACCEPTED (composition)

**The node list is exhaustive.**
- **(A)** x algebraic over C(t): X84 `algebraic_centre.md`. "Cases 1 (except its log-regular branch) and 2 hold at
  every h_F" (X84 REVIEW l. 71-72).
- **Otherwise,** the prime over the generic point of t = 0 of the (t, x) projection. It is an extension of the t-adic
  valuation of C(x)(t); it is divisorial; X = x-bar is not in C. Its branches:
  - **G-tr:** [b400eeac], "at all constants (so ... h_F = 0 too)" (X75 REVIEW l. 491).
  - **Lo:** X84 `slope_projection.md`, valid at every h_F (same X84 REVIEW lines).
  - **D-regular.** Here l = -Dt/t lies in O. Level two gives w <= 2. For w < 2, dX = h_F - X^2. The orders:
    - w <= 0: [a5f03b8f], at all profiles, the h = 0 case written (`regular_center.md` l. 12-16, 38);
    - 0 < w < 1: verdict 1;
    - w = 1: verdict 2;
    - 1 < w < 2 (needs X != 0) and w = 2: the X78 by-products at h_F = 0, ACCEPTED (X78 REVIEW l. 1492, 1573-1577).
- X83's X = 0 nodes do not arise, because X is not in C.
- M146 Theorem 1 is not needed, correctly (X84 REVIEW l. 83-86): x algebraic over C(t) with s algebraic over C(t, x)
  forces dim S <= 1.

**One link is missing for (T).** "S of the statement" assumes t is not constant; (T) does not. An invariant surface
with constant t is excluded by [90f798f4] at all constants (M142 REVIEW l. 39; X84 REVIEW l. 82). X89's verdict 6
also uses it implicitly, because [bd5c8b3e] assumes t is not constant. With that sentence, and X89 REVIEW verdicts 1
and 6 (an S of (T) at h_F = 0 is a surface; ACCEPTED), the composition gives **(T) at h_F = 0: proved (ACCEPTED,
composition)**.

**(D).** It is M144 REVIEW verdict 5, "(T) at h_F = 0 implies (D)", accepted in outline as an implication ("traced at
the level of the fact statements, not node by node"). So (D) is **accepted in outline**, not more, until someone
traces that implication node by node. `result.md` l. 172-173 says so correctly, at CLAIM; the grade now rises to
"accepted in outline" for (D) and ACCEPTED for (T) at h_F = 0.

### 4. The case table over t = 0 (problem 1; `result.md` §2): accepted in outline (as a map of known results)

The table is a correct reorganization:
- every pointer and grade I or my sub-agent spot-checked is quoted correctly;
- the subjects: R.0 curve at h_F = 0, R.2 curve, R.3 surface, II and III curve, G-tr, Lo, A;
- I checked §2.3's "Lo is surface-only" by hand, and it is right (nu(V) = 1 - lambda, nu(Dx) >= nu(V)).

It is not "one argument": it has one framework and one table with shared faces, and different closing arguments. The
lane says so plainly, and its reason (§2.3: the residue P-bar is rigid at a transversal place, free at a tangent
prime) is right.

`lane/shared_faces.txt` (the curve table recovered from the same face file) was not rerun. It is an incidental CLAIM.

### 5. Hypothesis ledger (problem 2; `result.md` §4): accepted, with three corrections (Errors 2, 3, 6)

The main point is right: after this lane, h_F != 0 is used only in curve type (i) and X83's wall, and both have
ACCEPTED h_F = 0 replacements (the second is now verdict 2). delta != 0 is used everywhere outside the framework.

### 6. Entry II for surfaces through 2 x0^2 = h_F (`result.md` §2.4): accepted in outline

- The three identities are in the ACCEPTED `swarm/X75/alt2.md` l. 27-31: v1 = 0, then z1 = 0, then
  12(h_F - 2X^2) = 0. There is no division and no case split, at every h_F. M152's ACCEPTED generator asserts the
  first two in its own chart (sub-agent's reading; M152 REVIEW l. 43-44).
- The leaf step is correct but not written in `result.md`: in G-tr, the leaf through a general point p of the divisor
  has x(p) = X(p) and l polar there, hence type (ii) by M137 `a_proof.md`. It is optional: §5 cites [b400eeac]
  first.
- The lane's own check `lane/type_ii_first.py` reads `scratch/M152/curve_ii_eqs_7.pkl`, which is not in git and has
  no recorded sha256.

### 7. Page count (`result.md` §7): CLAIM (estimate)

I spot-checked the `wc` numbers (`logarithmic_unbounded.md` l. 39-68: 30 lines, 1074 words). `subwall.md` is 149
lines, 1377 words in all, so "+60 lines, +900 words" counts only the statement-to-Step-3 part. The conclusion is
plausible: the curve half is unchanged, and the surface half is shorter only because of R.1 and M153's C8 pruning.

## Errors and overstatements

1. **Evidence not in git.** COMMON.md: "A file cited as evidence must be in git".
   - `.gitignore` l. 14 ignores `*.out`. So the first test's decisive transcripts are not in git:
     `brief/wall_h0.out`, `wall_h0_branches.out`, `wall_h0_const.out`, `wall_normal_h0.out`,
     `wall_normal_h0_uniform.out`, `run_firsttest.log`.
   - Neither are all transcripts in the table of `result.md` §6 and `lane/second/README.md` (`compare_*.out`,
     `reduce_own.out`, `conclude_own.out`, `controls_own.out`, `special_own.out`, `strata_own.out`,
     `transverse_own.out`, `sing_*.log`).
   - They should be committed as `.txt`. My own transcripts are `.txt` in `review/`, and they carry the grades above
     independently.
2. **`result.md` l. 140** (ledger, "R-lead, R.1 curve | yes | no"). The curve argument (`subwall.md` Remark 3,
   P-bar(X - P-bar) = 0 with L = 2X gives w in {0,1}) needs X != 0, i.e. h_F != 0. At h_F = 0 the type-(i) places
   have x, l -> 0 and are closed by M137's separate h_F = 0 branch. Correct entry: "h_F != 0: yes (X^2 = h_F != 0);
   h_F = 0: M137 `b_proof.md` branch".
3. **`result.md` l. 146** ("II surface: delta through the type-(ii) identities") contradicts §2.4 ("no delta"). The
   identities themselves contain no delta; delta enters through the type-(ii) normal form and [b400eeac]
   (`alt2.md` l. 9, 43; M152's only guard).
4. **`subwall.md` l. 37-40** ((F1) "Check: ... layers 0 to 4"). This should be a proof: invariance under
   (T, Z_j) -> (-T, -Z_j) gives (F1) at every layer. Lemma 1 needs it only at layer 1 of the even rows, together with
   the polynomiality of the layers in Z_j, which should be stated as a hypothesis on the rows.
5. **`subwall.md` Remark 3, l. 115-117.** Same point as 2: on curves at h_F = 0, X = 0, and the trace face gives
   nothing. Add "at h_F != 0".
6. **`result.md` l. 37, l. 60** (and `table_draft.md`): dX = h_F - X^2 holds for w < 2. At w = 2, dX = h_F - X^2 +
   beta·res(tz). This is harmless, because the w = 2 node does not use it.
7. **`result.md` §5, l. 158-173.** The constant-t branch of (T) is missing (verdict 3).
8. **`lane/subwall_engine2.txt` l. 13** (committed) contains a captured harness line ("[sw] 60 min since your last
   sync ..."), and so does `lane/second/compare_H.out`. Remove it.
9. **Grades in `result.md` §0 item 1, §5 and §6, and `subwall.md` l. 3** ("CLAIM", "not yet read by a referee"):
   superseded by verdicts 1-3.

No mathematical error found.

## Relation to the graph

Proposed new facts and changes. The graph merge copies them.

- **New fact: "No log-regular polar prime with a sub-wall spin pole and moving centre (M154)": proved, exact,
  ACCEPTED.**
  - Statement: let delta != 0, with all other constants arbitrary. Let S be irreducible, D-invariant, with the eight
    rows in I(S). Let nu be a discrete valuation of a finite extension of C(S), with nu(t) > 0, that is D-regular (D
    preserves the valuation ring and the maximal ideal). Suppose the residue X of x = a + delta t/2 is not in C and
    z = 2(c - d) - beta t satisfies nu(z) < 0 < nu(t z^2). Then no such nu exists.
  - At h_F = 0 the condition on X is X != 0.
  - Proof: precision of the faces by T-parity; the leading faces give l-bar = 2X and the trace dP = P(X - P); the
    spin-free faces give the profile stratum; at first order in (l - 2x, D(l - 2x), t z^2), C3, H30, H40 have
    determinant -2x^3/9, and H40 - 13/2 H30 + 215/6 C3 = -2/3 x^2 t z^2.
  - Evidence: two lane engines (raw rows), the fork's chart engine and the referee's engine (statement rows); all
    exact over Q.
  - Files: `swarm/M154/subwall.md`, `swarm/M154/lane/subwall_first_h.txt`, `swarm/M154/review/subwall_own2.txt`.
    Verdicts: `swarm/M154/REVIEW.md#1`.
  - Note: it replaces, at moving centre, the sub-square-root part of [0d12eb98] 5(b) (Taylor flow) at h_F != 0.
- **New fact: "No log-regular polar prime on the square-root wall with moving centre at h_F = 0 (M154 first test)":
  proved, exact, ACCEPTED.**
  - Statement: let delta != 0 and h_F = 0. There is no D-regular prime over t = 0 with x bounded, residue X != 0,
    and Z = T z a unit. This holds at every residue dimension and ramification.
  - Proof: X83's device scaled by X (l = L/X, p = P/X, E = d/X) gives an autonomous field. Then:
    - moving B: two resultants, nonzero (degree 30 on F, nonzero double resultant on G_0);
    - constant B outside {0, 1, 4}: impossible;
    - B = 1: nothing;
    - B = 4: L = 4X/3 or 4X, each on a 3-parameter profile stratum;
    - first transverse order: rank 10 for every profile and every beta != 0.
  - Evidence: three derivations of the faces, three elimination routes.
  - Files: `swarm/M154/brief/` (first test), `swarm/M154/lane/second/`, `swarm/M154/review/wall_*.txt`. Verdicts:
    `swarm/M154/REVIEW.md#2`.
  - The h_F = 0 sibling of [1acb4528].
- **[30ee138c] (T) at h_F = 0: open -> proved (exact, ACCEPTED, composition).** Evidence chain:
  - X89 REVIEW verdicts 1 and 6 (ACCEPTED): an S of (T) at h_F = 0 is a surface;
  - constant t: [90f798f4];
  - x algebraic over C(t): [0e11e0c0] (ii), (iii), every h_F;
  - generic prime of the (t, x) projection: transverse [b400eeac], loss in Dx [0e11e0c0] (i), D-regular with
    w <= 0 [a5f03b8f], 0 < w < 1 (new fact), w = 1 (new fact), 1 < w <= 2 [0d12eb98] by-products.
  - Verdicts: `swarm/M154/REVIEW.md#3`.
- With [a282cf5c], **(T) [a6f912ca] then holds at every complex profile**: partial -> proved. Also (R5) on the
  chart K Kb Q Qb != 0, which (T) is equivalent to by [a6f912ca]'s statement.
  - What [4033d044] still misses: the stratum K Kb Q Qb = 0 and the degenerate axis W = 0 (M144).
  - The merge should check [4033d044]'s "Missing" against this.
- **(D)** (M144 Relation 4, not yet a fact): "no real C^2 pair with items 1-3 of (N) along a closed curve with W != 0
  and h_F = 0". Accepted in outline, by M144 REVIEW verdict 5 with (T) at h_F = 0. Grade: accepted in outline.
- **Graph lag (already proposed by X89's referee, still not merged):** [866bc8b6] open -> proved (X89 REVIEW
  verdict 1); [30ee138c]'s "Missing" names threefolds, which X89 verdict 6 closed.
- **[0d12eb98] note.** At moving centre its sub-square-root part is superseded by the shorter new fact (no change of
  truth).
- **[1acb4528] note.** Its h_F = 0 sibling is the new wall fact.

## Open questions

1. **Can (D) be raised to ACCEPTED?** That needs M144 REVIEW verdict 5 traced node by node at h_F = 0 for real data:
   M142 steps 1-7, [c398917b] at h_F = 0, and [9a2c8571]'s non-elliptic clause. It is now the only non-ACCEPTED link
   between (T) and (D).
2. **(R5) on the whole chart.** With (T) proved at every complex profile, what exactly remains of (R5) [4033d044]?
   The stratum K Kb Q Qb = 0, the degenerate axis W = 0, and the dominance input [5d4db2d5] (whose dominance half X89
   uses). A precise statement of the remainder is needed.
3. **The X = 0 nodes of X83's tree at h_F = 0** (bounded spin, 0 < w < 1, w = 1, 1 < w < 2, all with X = 0). They are
   not needed for (T) any more. Are they needed for anything? If not, the tree should mark them "not needed".

## What it answers

- **Problem 3 (X89-b), the reason the lane was launched: answered, yes.** Both open D-regular nodes at h_F = 0 are
  closed, the w = 1 node by the brief's first test, and every other node is ACCEPTED. With X89 and [90f798f4], (T)
  holds at h_F = 0. The premise was right: X89-b was the last open piece of (T) at h_F = 0, and through M144 v5 of
  (D). The brief also asked the right local question; it predicted the obstacle at 0 < w < 1 (the trace allows P = 0),
  and the lane went around it at the first transverse order.
- **Problem 1: answered honestly, as "a reorganization, not one argument".** The table is correct and useful as a map.
  The surface half gets shorter: R.1 replaces a Taylor-flow and continuation proof by a 3x3 determinant. The curve
  half does not.
- **Problem 2:** answered, with the corrections above.
- **Item 4 (second derivation of w = 1):** the fork's derivation was internal. The referee's re-derivation makes it
  independent.
- **Item 5 (page count):** an estimate. Surfaces about 30 -> 19 pages, curves unchanged.

## Tools and techniques

- **First transverse order in a small amplitude** (`subwall.md`). At an intermediate weight (0 < w < 1) the wall faces
  hold to first order in B = t z^2, with a precision lemma that comes from the T-parity of the rows. Then a few even
  rows give a linear system in (n0, n1, B). This turns a "fractional weight" node into one determinant.
  - Candidates: X83's other intermediate-weight nodes (G with 0 < m < 1, the internal wall 2m = 1), and the curve
    pole classification's parametric strata.
  - It needs a certificate kind with two small parameters (the lane's "two-scale congruence chart"; `result.md` §8).
    That is worth adding to M152's format.
- **The statement-row wall engine** (`review/reng.py`, about 250 lines). It builds truncated Laurent series in T over
  python-flint from `rows_jet.txt` and `field.txt`: c, d = ±Z/(4T) + (x - l/2)/2 ± beta T^2/4, and the jets
  r_j = (D - sigma)^j c / c. Every face and transverse computation of this review runs in about 1 min.
  - A practical point: in the statement's chart the W11 information sits at first order in B of the pair (E1, E2),
    since their spin-free faces are proportional (1/64). Its precision at 0 < w < 1 rests on layer 1 of E2 having
    Z-degree >= 2. Anyone using the statement rows at sub-wall weights needs this.

## Important

- **(T) at h_F = 0 [30ee138c] is proved (ACCEPTED, composition)**, and with [a282cf5c], (T) [a6f912ca] holds at every
  complex profile. The merge should update [30ee138c], [a6f912ca], [4033d044]'s "Missing" and [866bc8b6] (X89's
  pending change).
- **(D) is accepted in outline only.** Its last link, M144 REVIEW verdict 5, is an implication accepted in outline. Do
  not record (D) as proved.
- **Commit the evidence transcripts** of the first test and of `lane/second/` as `.txt` (Error 1). Until then the
  grades rest on the referee's own transcripts in `review/`.

## Next steps

1. **A short lane (or the orchestrator): trace M144 REVIEW verdict 5 node by node at h_F = 0** (open question 1).
   That would make (D) ACCEPTED. It is a reading task of 1-2 hours.
2. **State the remainder of (R5)** after (T) (open question 2). That is a graph task for the merge; it may also yield
   a statement file.
3. **For the readable proof of round 17** (proof map S2-1):
   - replace X78 5(b)'s sub-square-root interval and `bounded_speed_divisor.md` by `subwall.md`;
   - prune C8 (M153);
   - write the X89-b composition as one page with the node list of verdict 3.
   The lane's idea §9 (R.0 and R.1 with one leading step, a resultant over the mixed cubic) would remove X75's
   `regular_position_prime.md` (138 lines) as well, and is worth an hour.
4. **A certificate kind for two-scale congruences** in M152's format, so that the sub-wall node becomes checkable by
   `check.py`.
