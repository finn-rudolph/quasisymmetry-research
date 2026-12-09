Last updated 2026-12-09 by S5 (Claude Opus 5.5)

# The order of the formalization

Every lane is one Lean lane: 4 cores, 3-5 GB (6 GB where it imports the frozen data, as X91 and M169 do), at most
three at once on the workstation; certificate runs above 5 GB go to chunks or to the cluster. Writer: Fable for
careful statements that matter beyond (N), Codex otherwise. Review: careful (`rules/lean/STATEMENT_REFEREE_CAREFUL.md`)
or light; proofs by the proof referee (the check). Node ids and groups: `nodes.md`; definition files: `definitions.md`
(numbers #1-#11); certificate kinds: `certificates.md` (k1-k16).

## Where (T*_4) enters, and the explicit hypotheses

The top layer (M156 §§2-7) uses the core exactly once, in the constancy step. Along an arc with Q ≠ 0 the bridge
gives the frame-quotient curve P with P' = D(P) and R_0..R_3 = 0 at the pair's constants. Then (f∘P)' = (Df)∘P makes
every element of J vanish along P; (T*_4) puts (Dξ)^m in J, so (Dξ)∘P = 0 and P is constant on the arc. So M156's
Steps 1-2 (the maximal-subarc prime, the trichotomy) leave the top layer and become the proof of (T*_4) from its
parts (K1); Step 3 needs only local constancy and the continuity of |Q| (no ODE uniqueness). Because B is C^∞ in
`QS.N`, M156's Lemma 5 and the bootstrap of Lemma 10 drop out as well.

Hypotheses of the composition (theorem `A → B → … → N`, never axioms):

| hypothesis | content | discharged by |
|---|---|---|
| `TStar4` (frozen) | (T*_4), ideal form | K1 from `TCore`, `TCurve`, `TConstCurv`; these by K2 (curves, constant curvature), K3-K5 ((T)) |
| `Level2` | (C2): g' = h_F K − 2ḡQ, 4 Im(K̄g) = w_0 on every arc (M126 Thm 3(a)) | H2 (fibre degree ≤ 1; small) |
| `Bridge` | (R1), (C1), (C3): on an arc with Q ≠ 0, P' = D(P), R_0..R_3 = 0 at the pair's constants | H3, the verified expansion (S4: the largest analytic item; a reasonable long-term hypothesis, two engines agree) |
| `QZero` | Q ≡ 0 on an arc ⇒ t = 1/(KK̄) and a = g/K constant there (8af2d63b, read as M156 (C6)) | H3 at Q = 0 and H4 (8af2d63b's conic argument) |
| Weyl's lemma (not for `QS.N`) | a C^1 field with curl B = div B = 0 is C^∞ | W (3-6k lines, S4); needed only for (N) with B ∈ C^k, k < ∞ |

The checker's soundness is never a hypothesis: it is proved (M169, C1) before any certificate is used.
`native_decide` stays forbidden.

## Today, 9 Dec: statements only (and witnesses)

Three Lean lanes at once: M169 (running) and two new ones. All three start from frozen files only and own disjoint
definition files, so the shared definitions are written first and never twice.

| lane | scope | writer, review | inputs | depends on | size |
|---|---|---|---|---|---|
| **M169** (running since 12:21) | the certificate format, the checker with kernel range checks, its soundness and the bridge to X91's `TermTable` and `chartDerivation`; first certificate Theorem A's A1. Owns #6, #7 | Opus (the user's choice), careful (`lean/statements/CertSound.md`) | its brief; `certificates.md` (ready now) | – | cores 8-11, 6 GB, until 18:21 |
| **T1** (proposed M170) | the core's parts in four-row ideal form. Def #1 `TStarPrimes`. Statements: `TCore` = (T) at δh_F ≠ 0 [a282cf5c]: no D-stable moving prime I ⊇ J with trdeg ≥ 2; `TCurve` = (P4) [c398917b] at δh_F ≠ 0 (the route needs no more, and M155's machine-checked leaves cover alt. 1 only at h_F ≠ 0): a D-stable moving prime ⊇ J of trdeg 1 has t constant mod I; `TConstCurv` = (P5) [90f798f4] at δ ≠ 0: a D-stable prime ⊇ J with t constant mod I is not moving; `TStar4OfParts` = `TCore → TCurve → TConstCurv → TStar4` (light). English texts first; witnesses (hypotheses met, e.g. the stationary point of `TStar4Proper`; the guard δ ≠ 0 needed) | Fable, careful (the user named (T)) | NPN §§4-5; M163 `result.md` §2, §3.3 Lemma 1; M156 (C4), (C5); X75 `result.md`; X73 `constant_curvature.md`; the facts | frozen `TStar*` | 4 cores, 6 GB, 4-5 h |
| **T2** (proposed M171) | the pair and axis layer. Defs #2 `FieldFunctions`, #3 `Frames`, #4 `Profile`, #5 `AxisData`, committed first. Statements (C^∞ pairs, `IsPair ∞`): `Level2`, `Bridge`, `QZero` (careful); `NOfInputs` = `Level2 → Bridge → QZero → TStar4 → N` (light): the check that the hypotheses are what M156 §§4-7 use. English texts first; witnesses (small proofs allowed) | Fable, careful | M156 §0-§7, (C1)-(C3), (C6), Lemma 10; M126 Lemma 4.1 (Q, the frame); NPN §§3-4, (R1); S4 §4.5 | frozen `Space`, `Curves`, `Pairs`, `TStar*` | 4 cores, 5-6 GB, 5-6 h; if short, `QZero` and `NOfInputs` move to M1a |

A fourth, if a slot frees today: **W** (Codex, careful as a lasting hypothesis, 1-2 h): `WeylField` (a C^1 field on an
open set with curl B = div B = 0 is C^∞ there) and `NOfWeyl` = `WeylField → N → N_C1` with `N_C1` the C^1-pair form;
frozen files only.

**Before tomorrow:** the careful referees of T1, T2 (and M169's statements); the freeze of #1-#5 (the user's go). No
lane of tomorrow writes a definition that #1-#7 hold.

## From tomorrow: the bulk, in four tracks

Mostly Codex, light statements, proofs reviewed by the check. Order inside a track is top to bottom; tracks run in
parallel as the three slots allow (cluster jobs of 12 h for kernel-heavy certificates). Sizes: S4's estimates in
Lean lines (`strategy.tex` §4.1; the agents' rate is unmeasured, M169 gives the first number), so the number of
lanes per item is open; a statement lane is 4-6 h.

**Track C, certificates (first: every certificate rests on it).** Checkers and glue: about 15 % of 65-156k.
1. C1: the remainder of M169's soundness proofs (named `sorry` lemmas it leaves), and the agreement theorem with the
   frozen data. Codex. Needs M169.
2. C2: Theorem A (M163): data #8 (R_4..R_7, about 0.9 MB, generator extended), statement `EightRowsAreFour`
   (light), proof by the checker, chunked (DR_1, DR_2 in the kernel: 3 GB chunks). Codex. Needs C1.
3. C3: the P2/P3 pilot (M167-b): integer determinants and resultants in the kernel (k7, k8), Sylvester determinants
   at points (M153 route A), a 560-order minor mod p. Opus or Codex; measurement, not formalization. No dependency:
   can start tomorrow beside C1.
4. C4: the format's further step kinds with one soundness theorem each: k5, k6 (M152/M155 steps, nonzero hypotheses,
   splits), k10, k11 (series, leading forms), then k12 (symbolic exponents; the fan has no format yet, M158). Needs C1,
   C3.

**Track M, the top layer** (milestone M1 of M153/S4: 5-14k lines with the curve and calculus library).
1. M1a statements: `TheoremOne` (M156 Theorem 1 = f27f23fa entry 3; careful, Fable), the field step (Prop. 6), the
   flow box (Prop. 7, with "elliptic at p ⇔ h_F < 0"), the Riccati identity (Lemma 9), constancy (Prop. 11 in the form
   above), the endgame (Prop. 12) (light, Codex). Needs #2-#5 frozen.
2. M1b curve library: existence of Bishop and Frenet frames along a C^∞ curve; a closed curve with constant κ > 0 and
   τ is a circle (NPN (F3)(a)). Codex. Needs #3.
3. M1c proofs of the field step and the flow box (inverse function theorem in Mathlib; a local potential near an arc
   needs the Poincaré lemma, which Mathlib lacks, or the u-flow as coordinate). Codex.
4. M1d proof of `NOfInputs`: Riccati, constancy, endgame, normalization b = 1. Codex. Needs M1a-c.
   After M1d, `QS.N` holds in Lean modulo `TStar4`, `Level2`, `Bridge`, `QZero`.

**Track K, the core** (place lemma 3-8k, curves 12-30k, dimension and threefolds 9-24k, surfaces 9-24k).
Statements light (Codex) except the place lemma.
1. K1 proof of `TStar4OfParts`: minimal primes of the D-stable J are D-stable (M163 Lemma 1(a), (b)), trdeg 0 ⇒
   stationary, D(coord) in every minimal prime ⇒ in √J (0.5-1k lines). Codex. Needs T1. Can start tomorrow.
2. K2 curves: def #9 `Places`; statements of the place lemma [b3997828] (careful, Fable), of 58f63063 in M158's fan
   form at h_F ≠ 0, and of the leaves of [c398917b] (alt. 1-3) and [90f798f4]; then their proofs with the M152/M155
   certificates once C4 covers k5, k6, k10, k12. Places and Puiseux are the largest algebraic library item (7-15k).
3. K3 threefolds: def #10 `TStarGradings`; statements of [bd5c8b3e] and [beca9ab9] with trdeg (no Hilbert
   polynomials), [5d4db2d5] (dominance only, rows 0-8), [fa81b4a3] (N = 0, M165's `n0.tex` with its certificates
   C1-C8), [80f59c90], [0d40f6e8], [1955b97f]; proofs with k2, k3, k7, k8, k9 (C5's rank over a function field by a
   hand argument or stored syzygies). Needs T1, C1, C3.
4. K4 surfaces: first a research lane, not Lean, to restate [b400eeac] (smooth proper models with foliations) and
   [0d12eb98]'s 5(b3) (Fuchs theory) (S4 §4.6, §4.7); then statements of [0e11e0c0], [1acb4528], [0d12eb98],
   [a5f03b8f], [5dc10038] and, if they keep Φ, [d5aef20e] in M163 B.1's chart form.
5. K5 proof of `TCore` from (P1) [bd5c8b3e], dominance, N = 0 and the surfaces (M142 Link 6 with the route note of
   [a282cf5c]). Needs K3, K4.

**Track H, the hierarchy** (7-18k; discharges `Level2`, `Bridge`, `QZero`; after the tube library).
1. H1 tube library: def #11 (`Tube`): the tube map, fibre parts, Taylor along the axis; a Poincaré lemma near an arc.
2. H2 statements: `Levels`, the jet rows as data in M169's format (k15 sources), [9229f3d5] (careful, Fable), (C1)
   jets and the multipoles, the agreement of T2's Q with χ's c_2; proof of `Level2`.
3. H3 the verified expansion: the rows from the PDE (k15) and the chart identities (k4, [d25aee00]); proves `Bridge`.
4. H4 [8af2d63b]: from levels ≤ 4 at Q = 0, E = gḡ − h_F k constant, the conic and Bézout (M156 (C6)); with H3 at
   Q = 0 proves `QZero`.

**Track W** (low priority): the proof of `WeylField` (harmonic C^2 functions are C^∞; Mathlib has `HarmonicAt`, not
Weyl's lemma).

### Suggested first slots

| day | slot 1 | slot 2 | slot 3 |
|---|---|---|---|
| 9 Dec | M169 (running) | T1 | T2 (then W) |
| 10 Dec | C1 (or M169 continued), then C2 | M1a, then M1b | K1, then K3 statements; C3 on the cluster or when a slot frees |
| next | C4 | M1c, M1d | K2; then K3 proofs; H1-H2 when M1 ends; K4's research lane outside Lean |

**What stays out** (S4, R18 strategy): the prime tree, M137's 210 strata, the census, everything at h_F = 0, the
Killing clause, M126's 9-dim flow, the surfaces as written (until restated).

**Risks to watch.** (i) T2's Q and frame conventions must match the frozen rows (else `Bridge` is false or vacuous;
the careful referee checks it against M126 Lemma 4.1 and a numerical Killing field). (ii) `NOfInputs` is the test
that the hypotheses fit M156; a mismatch found later costs a careful re-review. (iii) The fan (k12) has no format;
the curve track stalls there until C4 designs it. (iv) N = 0's C5 (rank over a function field) has no certificate of
known size.
