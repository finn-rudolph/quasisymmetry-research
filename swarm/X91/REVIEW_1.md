# X91 careful statement review: (T*_4)

Referee: careful (`rules/lean/STATEMENT_REFEREE_CAREFUL.md`), Tue 8 Dec 23:11-23:22 EST 2026 (`date`). Lane commit
b202873. Blind back-translation: `review/back_translation.md` (23:13, before reading any source). Scripts and test
files: `review/`.

## Verdicts

| statement | verdict |
|---|---|
| `QS.TStar4` (`QS/Statements/TStar4.lean`) | **FAITHFUL** |
| `QS.TStar4Proper` (`QS/Statements/TStar4Proper.lean`) | **FAITHFUL** (witness; proved) |
| `QS.TStar4RowsOnly` (`QS/Statements/TStar4RowsOnly.lean`) | **FAITHFUL** (witness; proved) |
| definitions `QS/Defs/TStarChart.lean`, `TStarTerms.lean`, `TStarSystem.lean` | faithful |
| data `QS/Data/TStar4.lean` | equal to the source, term by term; generator reproduces it byte for byte |

No edits proposed.

## Comparison with the source

Source: `statements/N_proof_nodes.md` §4 (constants, chart, D, rows) and §5 ((T*), form (b)); M163 Theorem A; the
brief. Every point of the back-translation against it:

| point | Lean (back-translation) | source | judgement |
|---|---|---|---|
| constants | 14 free complex numbers δ, h_F, …, m_GGG, only δ h_F ≠ 0 | §4: fourteen complex numbers; §5: "fix complex constants with δ h_F ≠ 0" | same |
| chart ring | ℂ[t,c,d,a,u,v,η,ξ₀,ξ₁,ξ₂]/(tξ₀−1, cξ₁−1, dξ₂−1) = ℂ[t^±1,c^±1,d^±1,a,u,v,η] | O, U = {tcd ≠ 0} | same (the presentation is the standard one; ℂ-points = U) |
| D | the unique ℂ-derivation with D(x_i) = F_i (D(1/x) = −F_x/x² forced) | "the ℂ-derivation of O with Dt = …, Dη = E" | same; F_i equal to `field.txt` (below) |
| rows | R0_Xi, R1_W12, R2_W21, R3_H04 of `rows_chart.txt` at the constants | the same names | same (term by term, below) |
| J | span of Dⁿ R_j, n ≥ 0, j ≤ 3 (the differential ideal [R_0..R_3]) | form (b): all D^k R_j, k ≥ 0, j ≤ 7 | j ≤ 3 is the user's decision; harmless: by Theorem A (polynomial identities in O ⊗ ℚ[constants], so valid at every constant value) R_4..R_7 ∈ (R_0..R_3, DR_1, DR_2), hence the two differential ideals are equal. Lane flagged it correctly |
| conclusion | D(i) ∈ √J for all seven coordinates | Dt, Dc, …, Dη ∈ √J | same |
| h_F = 0 | not stated | §5: "at h_F = 0 (T*) is open"; brief: proved elsewhere | decision taken; not an error |

Remark (not an error): form (b) is equivalent to the geometric (T*) at each fixed k (char 0, O Noetherian: the minimal
primes over a differential ideal are differential, Seidenberg), so stating the ideal form loses nothing.

**Data, checked independently of the generator.** `review/decode_lean.py` re-implements `factors` (bijective base 24),
`numerator` and `eval` from the Lean definitions and decodes `QS/Data/TStar4.lean`; `review/compare_source.py` parses
`field.txt` and `rows_chart.txt` with its own parser (cross-checked against the source's `laurent.py`), maps the
symbols ti, ci, di to negative exponents of t, c, d, and compares the Laurent polynomials exactly
(`swarm/sw run X91 swarm/X91/review/compare_source.py .`):

    D_t 4, D_c 4, D_d 4, D_a 3, D_u 36, D_v 36, D_e 142, R0_Xi 768, R1_W12 2902, R2_W21 2895, R3_H04 9424 monomials:
    all EQUAL

So the monomial encoding, the signs and scales, the inverse symbols (powers of 1/t, 1/c, 1/d up to 3) and the order
of the 14 constants (`Constants` fields = `symbols` slots 10-23 = the source names) are right. No monomial carries a
variable and its own inverse. The decoded D_t, D_c, D_d, D_a agree with the closed forms of §4
(e.g. D_t = t(2(c+d−a) − δt), D_d = d(v − σ)); D_u − D_v = 2η − u² + v² as §4 says. The term count of R2_W21 is 2895
(source file and its README); the brief's 2894 is a typo, flagged by the lane.

**Generator.** `swarm/sw run X91 lean/gen/tstar4.py` and `lean/gen/tstar4_witnesses.py` rerun: `QS/Data/TStar4.lean`
6c21b94f…2773, `QS/Data/TStar4Witness.lean` 39c2379f…9e76 (both = register), `QS/Tests/TStar4.lean` 1590c3c7…80e8;
all byte-identical to the commit (git status clean).

## Junk values, satisfiability, triviality

- No division other than the ℚ scales (denominators 1, 32, 512, 64, 1024, 196608), no `fderiv`, no ℕ subtraction;
  1/t, 1/c, 1/d are genuine units of the quotient. No junk value enters.
- The only degenerate case is J = ⊤, where `TStar4` holds trivially at that k; `TStar4Proper` shows it is not so at
  every admissible k (for generic k it may well be: the Killing data have dimension 10, M163 Theorem F; this is the
  source's statement too, not a defect).
- Hypotheses satisfiable (any k with δ h_F ≠ 0). `TStar4RowsOnly` shows that the iterates matter: with J replaced by
  the ideal of the rows alone, `TStar4` would be false at the witness k. Both witnesses therefore test the two things a
  mis-stated J could get wrong (vacuity, missing derivatives).
- Witness values checked on the source polynomials by my own evaluator: at (t,c,d,a,u,v,η) = (1,1,−1,2,0,0,0),
  δ = h_F = −4, the "stationary" constants give all seven components and four rows 0; the "moving" constants give
  rows 0 and Dη = 4 (Lean: 2048/512).
- Usability: the ideal form gives (N)'s step directly. For a curve P with P' = D(P) and R_j(P) = 0, all Dⁿ R_j vanish
  along P, and F_i^N ∈ J forces P' = 0; the evaluation at a point is an algebra map out of `ChartRing`, as the witness
  proof (`QS/Proofs/TStar4WitnessPoint.lean`, `point`) already builds for integer points.

## The module system (`module`, `public import`, `@[expose] public section`)

- **Meaning: no effect.** The kernel terms are the same; `@[expose] public section` makes every definition public with
  its body visible, so importers can unfold `TStar4`, `J`, `D` by `rfl`. Mathlib v4.36 itself is written in modules.
- **Combination with X90 (non-module):** tested in a scratch worktree (X91 + X90's `Space`, `Curves`, `Pairs`,
  `Statements/N`; test files `review/combo_plain.lean`, `review/combo_module.lean`):
  - a **non-module** file importing both `QS.Statements.N` and `QS.Statements.TStar4` builds, and X91's definitions
    unfold by `rfl` there (`TStar4 = ∀ k, …`, `J k = Ideal.span …`). No name clashes (X91 lives in `QS.TStar`,
    `QS.TStar4*`).
  - a **module** file importing both fails: `error: cannot import non-module QS.Statements.N from module`.
  - converting X90's four files mechanically (add `module`, `import` → `public import`, `@[expose] public section`)
    builds without other change, and then the module file importing both builds. (Not tried: X90's other files,
    `CircularFields` and the witnesses.)
  - Lake also warns on every X90 file: "imports … from package mathlib, which is designed for use with the module
    system; consider adding `module`".
- Recommendation: one convention for the project, the module system (Mathlib's). Converting X90 before its freeze is
  a header-only diff (a short re-check); otherwise every file that imports X90's statements must stay non-module.
  `lean/README.md` says nothing on this; a line there would settle it.

## The check

Fresh build (the lane's `.lake/build` moved aside and rebuilt; the old copy then deleted), lane commit b202873,
`SW_MEM_GB=6 swarm/sw lean X91 lean/check.sh`, 23:15-23:18: **PASS**. Register 14 rows, 0 frozen, 15 project files;
0 forbidden constructs; `lake build` exit 0 (Data.TStar4 59 s, Proofs.TStar4WitnessRows 72 s, the rational-point test
`QS/Tests/TStar4.lean` 12 s); one `sorry`, `QS.TStar4.proof`; 749 declarations with only `propext`, `Quot.sound`,
`Classical.choice` (and `sorryAx` in `QS/Proofs/TStar4.lean`); `TStar4Proper.proof` and `TStar4RowsOnly.proof`
proved (kernel `decide +kernel` on 96-term blocks; `maxHeartbeats 3000000` carries its comment).

## Ambiguities for the user

- None that change the meaning. One decision to take: whether the project's Lean files are modules (X91) or not
  (X90). Recommendation: modules; convert X90's files before they are frozen (header-only, tested on the (N) chain).

## Graph and other lanes

- Nothing changes the graph.
- X90 / the merge: a module file cannot import X90's statements as they stand (above). Bears on the merge of X90 and
  on M167 (Lean pilot) if it writes modules that import X90's files.
