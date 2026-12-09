# X97 · light statement review

Light statement review of lane X97 at worktree head `148271a` (branch `X97`), following
`rules/lean/STATEMENT_REFEREE_LIGHT.md`. Lean ran on cores 0-1 with a 3 GB cap and `LEAN_NUM_THREADS=1`. 3 GB was
enough for every check I ran. My files are in `review/`.

## Verdicts

| Statement or file | Verdict |
|---|---|
| `QS/Defs/TStarRows8.lean` (`rowTable8`, `row8`, `theoremAGenerators`, `upperRowExpansion`) | **FAITHFUL** |
| `QS/Data/TStarRows8.lean` (R₅, R₆, R₇) | **FAITHFUL** (exactly M146's rows) |
| `QS.CertA2` (`lean/QS/Statements/CertA2.lean`) | **FAITHFUL** |
| `QS.CertA3` (`lean/QS/Statements/CertA3.lean`) | **FAITHFUL** |
| `QS.CertA4` (`lean/QS/Statements/CertA4.lean`) | **FAITHFUL** |
| `QS.EightRowsAreFour` (`lean/QS/Statements/EightRowsAreFour.lean`) | **FAITHFUL** |

No Lean edit is needed. Optional docstring edits that do not change the meaning are listed at the end. The register
rows (`lean/STATEMENTS.md` l. 117-122) are correct as written: `light`, `draft X97`, and the data row has the
command and the sha256. The data file's sha256 is `b7223a2c…a41de2`, which matches its row.

### The definitions

- **`rowTable8`.** It is `Fin.addCases` of X91's frozen `rowTable` (R₀-R₃) and `![R4_H13, R5_H22, R6_H31, R7_H40]`.
  R₄ is M169's frozen table, as the brief asks (A1 is not restated). `review/selectors.lean` checks each of the eight
  entries by `rfl`, in M146's order Xi, W12, W21, H04, H13, H22, H31, H40. It also checks
  `row8 k (castAdd j) = row k j` (`review/selectors.txt`, exit 0).
- **`theoremAGenerators`.** It is `R0, R1, R2, R3, D k (row k 1), D k (row k 2)`, using X91's frozen ℂ-derivation
  `D k`. That derivation kills the constants and has `D t⁻¹ = −t⁻² D t`, which is M163's `D` on the Laurent chart.
  Entries 3-5 are checked by `rfl`.
- **`upperRowExpansion k i`.** It is `∑ⱼ proj (specialize k (coefficients i j)) * gen j`, with X95's frozen
  coefficient grid. `review/coefficients_decode.py` decodes all 20 tables with my own base-24 decoder. Each one
  equals the coefficient displayed in M163 Theorem A exactly: −τⱼ on R₀; then R₁, R₂, R₃ = binom(4,j)/tʲ, DR₁ and
  DR₂. The empty table `⟨1, []⟩` is 0, which matches the zeros of A1 and A2
  (`review/coefficients_decode.txt`: ALL OK).

### The data

`review/identities_modp.py` parses the Lean files with its own parser, not the lane's or M167's. It compares every
table the statements name with M146's `rows_chart.txt` and `field.txt`, term by term and exactly. The tables are R₀-R₃
and the field from `TStar4.lean`, R₄ from `CertA1Table.lean`, and R₅-R₇ from `TStarRows8.lean`. All are equal,
including the scales 1/32768, 1/49152 and 1/196608 of R₅, R₆ and R₇ (`review/identities_modp.txt`).

M163's own copy of the rows (`swarm/M163/lane/rows/`) has different sha256s from M146's. Its polynomial lines are
identical, though: only the comment headers differ (`review/m163_rows_copy.txt`). So M163's identities were verified
on exactly these polynomials.

### `QS.CertA2`, `QS.CertA3`, `QS.CertA4`

Each says `∀ k : Constants ℂ, row8 k (4+i) = upperRowExpansion k i` for i = 1, 2, 3. That is M163 Theorem A's
identities 2, 3 and 4 in X91's Laurent chart ring ℂ[t±,c±,d±,a,u,v,η], at every complex value of the 14 constants.
The source states them "in 𝒪⊗ℚ[constants]", as identities of Laurent polynomials with all constants symbolic
(§3.1). Over ℂ, holding at every specialization is the same as holding as a symbolic identity. There are no junk
values: the only divisions are the tables' positive integer scales and the unit t⁻¹.

**They are plausibly true; I expect they hold.**
- M163 verified them with all constants symbolic, and its referee reproduced this (REVIEW verdict 1, ACCEPTED).
- M167's pilot checked them in the kernel on the same M146 rows (A2S-A4S, A2D-A4D).
- Here, `review/identities_modp.py` evaluates both sides of all four identities mod 2^61−1, from the Lean-decoded
  data, with D defined as X91 defines it. All four hold at four random points: two generic, one with δ = 0 and one
  with δ = h_F = 0. The negative controls fail as they should: the DR terms dropped, or the R₃ coefficient of A3
  shifted by 1. This is internally checked evidence, mod p, not a certificate.

**They are provable by the frozen checker within M167's costs, with chunking.**
- The template exists: `checkDeriv` for DR₁ and DR₂ (the δ hypotheses for 512·D are met as in
  `QS.CertDeriv_witness_chart`), `checkTable` bridges, and `checkSum` sums.
- M167's costs: A2S 39,104 products at 2.30 GB; A3S and A4S 54,785 and 56,946 products at 2.98 and 3.03 GB; D(R₁)
  120,664 D-products at 5.72 GB in one theorem, or at most 3.05 GB in three blocks.
- Under a 3 GB cap that includes the imports (M169 measured 1.6 GB of import in a 2.7 GB run), the largest steps
  must be split further: DR₁ and DR₂ into about 4-6 blocks each, and the A3 and A4 sums into 2-3 stored partial sums.
  The format supports all of this unchanged.
- Expected cost: a few minutes of kernel time in all, with no cluster needed. The lane's handoff (result.md) says
  the same.
- Two costs are not yet measured. M169's `checkDeriv` has run in the kernel only on a 30-term witness; M167's
  D timings came from M167's own checker. M173 measured the low-64-bit hash pitfall only for `checkSum`. The proof
  lane should time one block of DR₁ first.

### `QS.EightRowsAreFour`

`∀ k, span(row8 k) = span(theoremAGenerators k) ∧ ∀ j : Fin 8, row8 k j ∈ J k`.
- The first conjunct is consequence 1 (equality of ordinary ideals of 𝒪) exactly.
- "⊆" follows from CertA1-A4.
- "⊇" uses the constant pivots: 1/4 on DR₁ in A2, where DR₂ has coefficient 0, then 1/6 on DR₂ in A3. These match
  §3.1 of the source and hold for every k, including δ = 0.
- The second conjunct follows from the first, because R₀-R₃ and DR₁, DR₂ are iterates of order 0 and 1 in the
  frozen `J k`. With the frozen `J_le_iff_rows` it gives consequence 2 for every D-stable ideal, so in particular for
  I(S) of an irreducible D-invariant S. That is the form the brief asks for.

**I expect it holds.** Its proof needs only the four identities and short algebra. One step is to convert `QS.CertA1`'s
displayed form to `upperRowExpansion k 0`. coef1_0 = 2cd − cu + δω_G/6 = −τ₁, as decoded.

## Ambiguities for the user

- **δ = 0.** M163 assumes δ ≠ 0 throughout its notation, but Theorem A is a symbolic identity "for every value of
  the constants". The two readings are "all k" (the Lean) or "δ ≠ 0 only". Recommendation: keep all k. It is
  stronger and true: checked here at δ = 0 and at δ = h_F = 0, and graph [9229f3d5] records M149's form of the same
  identities with "no guard".
- **Consequence 2.** It can be stated in algebraic form (the eight rows lie in `J k`; then, by `J_le_iff_rows`, they
  lie in every D-stable ideal) or in the source's geometric form (irreducible D-invariant S). Recommendation: keep the
  algebraic form. It implies the geometric one, and the brief chose it.
- **How A2-A4 are written.** They go through X95's frozen coefficient tables, not displayed formulas as in `CertA1`.
  Recommendation: keep the tables. They are frozen and decoded here term by term as Theorem A's display, and the
  proof lane bridges them like rows. A reader has to decode the codes: `review/coefficients_decode.txt` does it.

## The check

I ran `lean/check.sh` at `148271a` on cores 0-1 in a 3 GB scope. Result: **PASS** (`review/check.txt`).
- 88 rows, 82 frozen, 177 project files.
- 0 forbidden constructs.
- The build exited 0, with 23 declarations using `sorry`, all of them named proof placeholders.
- The axioms of 2,605 declarations are allowed.
- `CertA1` is proved. `CertA2`, `CertA3`, `CertA4` and `EightRowsAreFour` each show `sorry` under their own names.

The build was up to date: the lane had built everything. So I re-elaborated the 1.54 MB data file and its `#eval`
test under the same 3 GB cap with `lake lean`. Both passed, in 14 s and 9 s (`review/rebuild.txt`; peak memory not
measured).

The test is not vacuous. A copy with one expected value of R₇ changed by one unit fails
(`review/test_control.txt`). The lane's check was at `f33bf0b`; the only commit after it changes lane files and
nothing in `lean/`.

The word codes: 63 of the 27,572 codes are ≥ 2^64. The frozen R₄_H13 has 21 such codes, and M169 bridged it in
14.7 s. No two codes in either file share their low 64 bits, so M173's hash pitfall does not touch these tables'
bridges.

## For the proof lane and other lanes

- **Bridges.** `QS/Proofs/CertA1.lean`'s bridges `check_R0`, `check_R1` and `check_R3` are not `public`. The proof
  lane can re-run them (about 30 s) or ask for them to be exported. The packed copies X0, X1 and X3 are public data
  and can be reused.
- **Coefficient tables.** These are `TermTable`s, and `factors` is well-founded recursion. Bridge each one with
  `checkTable` like a row, or decode it by `simp`. Do the numeral algebra in a generic ℚ-algebra, as in A1: M169's
  instance-path lesson.
- **Cost.** Time `checkDeriv` on one DR₁ block before planning the chunks. Neither M169 nor M173 has measured it
  at row size.
- **Graph.** M163's Theorem A has no graph node of its own: the brief's `swarm/sw facts search Theorem A M163`
  returns 0 facts. The identities are recorded under [9229f3d5] (M149 Theorem 1; M163 REVIEW verdict 1). When these
  statements are proved, the graph merge could attach them there.
- **M163's evidence directory is not in git.** M163's scripts read `swarm/M163/lane/rows/`, and its `SHA256SUMS.txt`
  lists that directory, but the directory is untracked: it is only in the main checkout (`git status`: `??`). Its
  content equals M146's rows up to comment headers. That is the orchestrator's call under "a file cited as evidence
  must be in git".
- **Data size.** The plan estimated about 0.9 MB of data for R₄-R₇. R₅-R₇ alone take 1.54 MB, and R₄ adds 0.52 MB in
  the frozen file. This is still under 2 MB per file, so nothing needs to change.

## Optional docstring edits (meaning unchanged)

These follow `lean/README.md`: "the docstring gives the source (file, section, graph id)". The frozen `CertA1`
omits the graph id too, so these edits are not required.

1. In each of `QS/Statements/CertA2.lean`, `CertA3.lean`, `CertA4.lean` and `EightRowsAreFour.lean`, append to the
   docstring, before ` -/`, the line
   `Graph: [9229f3d5] (M149 Theorem 1, the same identities; \`swarm/M163/REVIEW.md\` verdict 1).`
2. In `QS/Statements/EightRowsAreFour.lean`, replace `Theorem A, consequences 1–2 in the frozen chart.` with
   `Theorem A, consequence 1, and consequence 2 for every D-stable ideal (with the frozen \`J_le_iff_rows\`).`

## Files

`review/check.txt` (the check), `review/identities_modp.py` and `.txt` (data against M146, the identities mod p),
`review/coefficients_decode.py` and `.txt` (X95's tables against Theorem A), `review/selectors.lean` and `.txt`
(`rfl` checks and the printed statements), `review/m163_rows_copy.txt` (M163's rows against M146's),
`review/rebuild.txt` (the data file and its test re-elaborated under 3 GB), `review/test_control.lean` and `.txt`
(the test's negative control).
