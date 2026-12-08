Last updated 2026-12-07 22:57 by the record's referee of round 18 (Claude Opus 5.5)

# Round 18: review of the close (graph merge and record)

Checked: every change to `knowledge/graph/` since 032ceac (24 modified facts, 20 new ones, `layout.toml`) against the
verdicts it quotes in `swarm/{M155,M158,M159,M160,M161,M162,M164,M165}/REVIEW.md`; the merge's edits to lanes' files
(the items "For R18's merge" in `rounds/R18/LANES.md`) against their sources; `rounds/R18/RESULTS.md` claim by claim
against the reviews, `rounds/R18/LANES.md`, `rounds/R17/RESULTS.md` and `git log`. `swarm/sw facts check` passes after
the corrections below (560 facts, 0 errors, 0 warnings). `statements/KNOWN_THEOREMS.md` was read only where it cites
the new facts (its ids are updated).

## 1. The graph merge

**What holds.** Every new fact and every new evidence entry quotes the right verdict with the right grade and scope:
[58f63063] (M158 v1, v5, covers the pole part at h_F != 0), [c398917b] and [dc6ef8d6]/[b5a0c4ca] (M155 add. A5; M158
v5, v7, v9; M160 v8), [fa81b4a3], [cce31876], [1ca70906], [cb52114e], [bb93df15], [ba7a3d99], [6bf976cc] (partial: (b)
covered, (a) kept open as "not needed"), [9229f3d5], [5d4db2d5], [beca9ab9], [bd5c8b3e], [8af2d63b], [30ee138c] (M160
v1-v9, A2-A6, open questions 1-4), [866bc8b6], [80f59c90] (M165 v1, v3, v5, open questions), [0d40f6e8], [9075784b]
(M159 v1-v3, A1-A3), [6f16da08], [556a6c5b], [f6a438fe], [5161dee3] (M162 1.1-1.7, 2.1-2.6, A1-A4), [5f4242d9],
[47cc635d] (M161 v1-v4), [0e11e0c0], [af4f3f91] (M164 v1, v3, open questions). Levels follow the README's footing rule
(e.g. M165's "proved" entered as exact). The new route entry of [a282cf5c] composes M142 Link 6 with X89 v6 and X84
REVIEW_3 add. 4, all ACCEPTED, and replaces the X89 entry it absorbs; acceptable. The tag `off-route-N` and the
"off the route" notes (on [28d6e278], [669e3fa2], [5e09f856], [935284c5], [30ee138c], [8deda986], [4e61c220],
[7f4c1a9f], [9a2c8571], [5c076437]; notes on [d5aef20e], [bd5c8b3e], [5d4db2d5]) are bookkeeping from S3's
unrefereed strategy (Fig. 1, S3-5), as LANES.md asked; they change no status or grade, and no route fact depends on
them ([f27f23fa] uses [9a2c8571] only in its M144 entry, [aaa52484] is not on the route). Every cited evidence file is
in git.

**Corrections made.**

| Fact | Change | Reason |
|---|---|---|
| [03fc4d4b] -> **[1955b97f]** (restated, same title) | The g != 0 clause now speaks of the centred residuals A~_i = A_i + B_i s_1/2 (first-h part equal to A_i at g = 0) and their row-dependent part c_1 A~_i - c_i A~_1, as M162 A2 and `q.md` §6 do; the g = 0 clause now says that omega_G, h_F omega_G, l_GG do not enter A_i and enter B_i only in its c_i-part (it said they enter "only" the corrections of v_0, e_0 while giving B_i with w_GG = l_GG + omega_G^2) | M162 REVIEW 2.1, Errors (b), A2, A3: Q1(b) is a statement about A~_i, and B_1 carries w_GG at z^4 on a radial line (M165 v3(d)), so "the first layer contains only g and k through depth 6" and "c_1 A_i - c_i A_1" were not what was accepted |
| [e8fbbaf3] -> **[aa9baea1]** | id only: its statement cites [1955b97f] | cascade |
| [580359e2] -> **[79b92cce]** (restated, same title) | "at fixed real constants" -> "at fixed constants"; "(first power, coefficients continuous at the helices)" -> "to the first power" (an ideal-membership question); `missing` now records that some power (Da D(a + delta t))^N is in I_infinity by (T), the curve half and the Nullstellensatz | M161 REVIEW open question 3 and verdict 5 (justified part) |
| [9075784b] | evidence level `numerical` -> `CLAIM` | mod-p ranks at random points are CLAIM (`rules/COMMON.md`), as the quoted verdict says |
| [0e11e0c0] | note pointer "X84 algebraic_centre.md l. 7, 45-57" -> "l. 7, 84-96" | the merge's insertion of `G_proof.md` shifted the transverse-layer section by 39 lines |
| [5d4db2d5] | note added: M159 v5's third route (X89's finite family excludes non-dominant threefolds whose position surface reaches t = infinity in a good direction; accepted in outline, not a proof) | M159 REVIEW, Relation to the graph: "Verdict 5: a remark under [5d4db2d5]"; the merge had left it out |

References to the three changed ids are updated in the graph, `layout.toml` and `statements/KNOWN_THEOREMS.md` (Sec.
6 item 8 now cites [79b92cce]).

## 2. The merge's edits to lanes' files

All match their sources:
- `swarm/M145/hierarchy.md` §5, Lemma H'': M160 `result.md` §2 and REVIEW v2 (coefficients, identities, the
  h_FFFF coefficients -c_j/(4t^2), the eta^2 coefficient -16cdt^2, the substitution caveat of v6).
- `swarm/M148/lane/result.md` Prop. 2 with E3: M160 v4 (top form m^5 t^3 cd(c+d)/48, 64t^2 T5 - 384 T3 = -384 top(E3)).
- `swarm/M158/result.md`: Errors 1, 2, 4 of M158 REVIEW (arclength lemma for (ii); the m = -1 cells empty at h_F !=
  0; the expected "DISAGREEMENT" line). Errors 5 (R.0 exclusion CLAIM) was not on the merge list; the file's header
  already grades everything "internally checked".
- `swarm/M160/result.md` l. 152, 203: the leftovers of M160 A8.
- `swarm/M164/G_proof.md` l. 48-49 and `swarm/X84/algebraic_centre.md` l. 28-30: the corrected simplicity sentence
  (M164 Errors 4); the X84 text is `G_proof.md` l. 12-51 verbatim with that sentence. Leftover, not wrong:
  `G_proof.md` l. 3-5 still says "not yet refereed".
- `swarm/X89/proof.md`: header pointing to `swarm/M165/n0.tex` as the canonical text (M165 REVIEW Relation 1).
- `rounds/R18/strategy/strategy.tex` l. 263, 335-338, 413: the M161 v4 correction and the M162 brief writer's g_0
  gb_0 remark, both marked as merge insertions.

Not done and not a merge item: marking in M158's table the t = 0 closings that use H40 (M160 REVIEW, Important;
LANES "For M158").

## 3. Corrections the record needs (`rounds/R18/RESULTS.md`)

| Line | Now | Correct text |
|---|---|---|
| 9 | "Fact ids are those before this round's merge; new facts are named by their reviews." | "New facts of this round's merge are cited by id (table in Sec. 4 of `rounds/R18/RESULTS_REVIEW.md`)", and add the ids where the text names a result by its review (Sec. 4 below). |
| 12-13 | "The pole table's 210 strata (M137) are the Newton-Puiseux fan of five raw rows ..." | "At h_F != 0 the pole table's 210 strata (M137) are the Newton-Puiseux fan of five raw rows ..." (M158 v1 scope: h_F != 0, poles of k only, without the profile-dependent data). |
| 19-20 | "M149-b is closed at level 4 by a certified helix (M161)." | "M149-b's identity in S3's form is excluded at level 4 by a certified helix (M161); variants with weights vanishing at the helix, Dulac-type coefficients and level 5 stay open." (M161 REVIEW, Errors: "close M149-b" overstates; closed in S3's form at level 4.) |
| 28 | "slope row, C3, raw W11, W30, W31" | "slope row, C3, raw W11 and the polarized pair W30, W31 of W12, W21" (M158 v1 names the rows W12, W21). |
| 31-32 | "whose format M155/1 is now ACCEPTED (M155 add. A5)" | "the checker (format M155/1) at commit 4534478 is now ACCEPTED (M155 add. A5) [dc6ef8d6]" (A5 grades the checker at that commit). |
| 70-72 | "at g = 0 the first layer carries k and the other first-layer constants only translate (v, eta) (Q1, ACCEPTED at every position; at g != 0 only k, g, g^2 through radial depth 6, A2)" | "at g = 0 the x-constant part of the first layer carries only k, omega_G, h_F omega_G, l_GG only translate (v, eta), and w-hat_GG enters the x-part only in its part proportional to c_i, invisible to norms and minors (Q1: v2.1 with Errors (b), A3; ACCEPTED at every position) [1955b97f]; at g != 0 the centred first layer carries only k, g, g^2 through radial depth 6 (A2)". The text as it stands repeats the overstatement that its own l. 101 lists as M162 Errors (b). |
| 72 | "(Q2, ACCEPTED at every position, A1)" | add [aa9baea1]; l. 73 "(P6)" add [f6a438fe]; l. 74 "(P7, ACCEPTED)" add [5161dee3]. |
| 76-77 | "(v3, CLAIM; exact at three rational positions, A1)" | "(v3, CLAIM; the depth-2 and depth-3 layers are first-order coordinate changes, exactly over Q at three rational positions, A1) [9075784b]" (A1 is about depths 2 and 3 at first order only). |
| 87 | "The user closed M149-b (17:08)." | "The user closed M149-b (commit 7a40109, 17:05; LANES.md says 17:08)." Minor. |
| 94-95 | "it is the second-order term of a coordinate flow (M159 v3)" | "it is the second-order term of a coordinate flow (M159 v3; the flow is CLAIM, mod two primes)". |
| 108 | Where it lives: "M165 REVIEW open questions 1-4; X89 REVIEW open questions 1, 2, 4" | add the graph: [9075784b] (four-jets), [80f59c90] (one direction, closed form), [ba7a3d99] (seven generators). |
| 110 | "9-row (T*) on the chart (new, M160 A4)"; open input "curve leaves alt1_R1 over Q, alternatives 2, 3; second engine for the surface reruns" | "9-row (T*) on the chart [bb93df15]"; open input: "M155-format certificates (E-form) for the six alt1 finite charts (five close over Q as exact runs, CLAIM), alt1_R1 over Q, alternatives 2, 3; second engine for the surface reruns" (M160 v10's list). |
| 112, 114 | | add [af4f3f91] (Lo_s, III_s); [5f4242d9], [47cc635d], [79b92cce] (M161). |
| 119 | "R17's four observations are answered or located (R17 RESULTS Sec. 3)" | "R17's observations 1-4 are answered or located (R17 RESULTS Sec. 3; its fifth is about process)". R17 Sec. 3 has five items. |
| 123 | "(M158 §7, heuristic; v6)" | "(M158 §7, heuristic per v10; v6)". Minor. |
| 126-128 | "... needs only the closings of the leaf cells, M160 v10's list. So far h_FFFF works only in Q ≡ 0 over C (H22, M160 v9)." | "... needs the closings of the leaf cells and a second engine for the surface reruns, M160 v10's list. So far h_FFFF is shown to be needed only in Q ≡ 0 over C (H22, M160 v9); it may work at alt3 places, whose first-exponent identity pivots m_FGG from an H row so that Xi5 may have a pole there (M160 v8, "a real gap"), and in the t = 0 closings that use H40, the only polarized row carrying Xi5 (M160 v2, Important)." |

Checked and right as written (no change): the round's span and commit times; every grade of Secs. 1.1-1.5 not listed
above; Sec. 2 apart from the pointers; Sec. 3 items 3-8 (the 59 against 45 survivors are M158 REVIEW's M4 chart; the
clock-time claims match the commits b5a3095 17:48, e504be1 19:31, M164 Errors, M162 A5); Sec. 4 (drops 99bb425,
6e6cb2a, e7e1150; ORCH.md 600ea0f).

## 4. New fact ids for the record

| Result (review) | Fact |
|---|---|
| N = 0 with rows 0-8 (M160 v1, M165 v1) | [fa81b4a3] |
| (T_3), threefold half with rows 0-8 (M160 v5, M165 v6) | [cce31876] |
| Lemma H'' (M160 v2, A2) | [1ca70906] |
| Q ≡ 0 over C fails with rows 0-8 (M160 v9) | [cb52114e] |
| 9-row (T*) on the chart (M160 A4) | [bb93df15] |
| N = 0 with seven generators (M160 open question 4) | [ba7a3d99] |
| Radial depths (M159 v1, M162 A1) | [0d40f6e8] |
| Four-jets at p_u, p_v (M159 v2-v3, A1-A3; M162 A4) | [9075784b] |
| Boundary function at q, Lemma 12 (M165 v3) | [80f59c90] |
| P1, meaning of g, k (M162 1.1-1.4) | [6f16da08] |
| P2, the 4 in C3 (M162 1.5) | [556a6c5b] |
| Q1, first layer at q (M162 2.1, A2, A3) | [1955b97f] |
| Q2, second layer at q (M162 2.2', A1) | [aa9baea1] |
| P6, k = 0 minors (M162 2.6) | [f6a438fe] |
| P7, no (g, k)-model (M162 2.5) | [5161dee3] |
| No level-4 first-power identity (M161 v1-v3) | [5f4242d9] |
| Periodic solutions near the helix; level-5 first power (M161 open questions 1, 3) | [47cc635d], [79b92cce] |
| Entry A at t = 0: Lo_s, III_s (M164 v3, open questions) | [af4f3f91] |
| M155's checker at 4534478 (M155 add. A5) | [dc6ef8d6] (supersedes [b5a0c4ca]) |

## 5. For the orchestrator

- Nothing in the graph contradicts a fact; no review shows an accepted fact wrong.
- M160 REVIEW's A2 cites `swarm/M148/lane/rows/field.txt`, which is untracked (it is in one of the untracked `rows/`
  directories of M146, M148, M149, M150 that predate this round). Not graph evidence; worth committing or citing the
  tracked `swarm/M146/attach/rows/field.txt` instead.
