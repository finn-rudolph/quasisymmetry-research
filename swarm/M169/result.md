# M169 result: the certificate format, its checker, soundness, and the first certificate theorem

Lane M169 (tooling), 9 Dec 12:21-. Worktree branch `M169`. All files below are relative to the worktree.

**Headline.** One certificate format (`CPoly = List (ℤ × ℕ)`, packed monomial codes, polynomial meaning in every
commutative ring), three kernel checkers with **proved** soundness theorems (no range hypothesis: every carry and
borrow condition is checked by the checker itself, so M167's carry gap is closed), a proved bridge from X91's frozen
`TermTable` data, and the first certificate theorem in final form: **`QS.CertA1`, Theorem A's identity A1 in X91's
`ChartRing` at every complex value of the constants, proved** (24012 products; one file, 40 s, 4.0 GB). The careful
referee found every statement FAITHFUL; its edits E1-E6 are applied. `lean/check.sh` passes; axioms of every M169
proof: at most `propext`, `Classical.choice`, `Quot.sound` (the pure `decide +kernel` witnesses `[propext]` or none).

## 1. Format and design decisions

Full text: `swarm/M169/design.md` ("For the user" lists the choices that bind later lanes).

- **Meaning.** A term `(c, m)` means `c · ∏ᵢ xᵢ^(digit i of m)`, digit = base 256. `eval x p` in any `CommRing A`
  at any `x : ℕ → A` (`QS/Defs/CertPoly.lean`). Infinitely many variables, nonnegative exponents: no code is out of
  range, and the meaning needs no units.
- **Laurent data** are stored as `β^k · f`, `β = (tcd)^16` (code 1052688; M167's "bias 16 per depth"); dividing by
  the unit `β` is part of the certificate theorem, not of the checker.
- **Symbols at the chart**: 0-6 = t, c, d, a, u, v, η; 7-20 = the fourteen constants in X91's order
  (`QS/Defs/CertChart.lean`: `chartVal k`).
- **Three checkers** (`QS/Defs/CertCheck.lean`, `CertTable.lean`; `List.rec`/`Nat.rec` style, evaluated by
  `decide +kernel`): `checkSum` (Σ qᵢXᵢ = 0), `checkDeriv` (Q = β·δP − k·P·δβ for every derivation δ with the given
  components; Euler form on the variables of β, so it never subtracts across a zero digit), `checkTable` (a packed
  copy equals c · x^s · numerator of an X91 `TermTable`: the bridge).
- **Range checks in the kernel.** Each product is formed only if `noCarry (orAll q) (orAll X)` (digit sums < 256 on
  the bitwise OR of the codes); derivative components likewise; the bridge's decoder checks each digit before it
  adds or subtracts a letter. Nothing is assumed of the generator.
- **One format for all data** (S5's question): data that statements name stay X91 `TermTable`s (new ones with raw
  literals); data the checks use are `CPoly`s, tied to the tables by one `checkTable` theorem per table.

## 2. Statements and their state

English: `lean/statements/CertSound.md` (committed a6c6ca0 before the Lean; witnesses extended e4aadc1),
`lean/statements/CertA1.md` (e4aadc1, before the Lean 7537351). Register rows: all `draft M169`.

| Statement | Says | State |
|---|---|---|
| `QS.CertSumSound` | `checkSum cs = true` ⇒ Σ eval q · eval X = 0 in every `CommRing` | **proved** (`QS/Lib/CertSum.lean`) |
| `QS.CertDerivSound` | `checkDeriv B k comps P Q = true` and δ has the components ⇒ eval Q = β·δ(eval P) − k·eval P·δβ | **proved** (`QS/Lib/CertDeriv.lean`) |
| `QS.CertTableSound` | `checkTable alph s c T P = true` and the letters agree ⇒ eval P = c·mono s·T.numerator z | **proved** (`QS/Lib/CertTable.lean`) |
| `QS.CertA1` | A1: R4 = 4ξ₀R3 + tc·R1 − τ₁R0 in `ChartRing`, all k | **proved** (`QS/Proofs/CertA1.lean`) |
| witnesses (13) | accept: A1L2, a derivation step of X91's D, X91's R0; reject: one coefficient changed (3), M167's `ctl_carry` construction and its literal codes, a borrow in the bridge, a carry and a repeated index in a derivative; at the chart: the letter hypotheses (E1) and the δ hypotheses for 512·D (E2) | all **proved** (`decide +kernel`, or the chart lemmas) |

Review: `swarm/M169/REVIEW.md` (careful referee, 13:05): all FAITHFUL; E1-E6 applied (7537351, e4aadc1). Its
ambiguity A1 (tables' scale left to the certificate theorem) is kept as is, as the orchestrator asked.
`QS.CertA1` and the six new witnesses were not in the reviewed commit.

## 3. The first certificate: `QS.CertA1` (= M167's A1L4)

- **Data** (`swarm/sw run M169 lean/gen/cert_a1.py`): `QS/Data/CertA1Table.lean` (523 kB: `R4_H13` as an X91
  table with raw literals, scale 1/49152, 9382 terms; the only data the statement names, in a file of its own so it
  can be frozen with the statement, review A4), `QS/Data/CertA1Rows.lean` (933 kB: packed X0, X1, X3) and
  `QS/Data/CertA1.lean` (679 kB: packed X4, the four cofactors, the list `a1`). Each below 2 MB (one file would be
  2.13 MB); each builds in about 10-20 s.
- **Identity checked**: Σ qᵢXᵢ = 0 with Xᵢ = sᵢ·β·Rᵢ (1/sᵢ the table scale: 49152, 196608, 1024, 64 for R4, R3,
  R1, R0), q4 = β, q3 = −β/t, q1 = −48·β·tc, q0 = 768·β·τ₁ (three terms); the sum is 49152·β²·(R4 − 4R3/t − tc·R1
  + τ₁R0). 24012 products.
- **Kernel cost** (`decide +kernel`, measured singly): `checkSum a1` 4.8 s; bridges R0 (768 terms) 5.4 s, R1 (2902)
  9.0 s, R3 (9424) 16.5 s, R4 (9382) 14.7 s. The whole proof file: 40 s wall, 4.0 GB peak.
- **Calibration** (scratch): four distinct copies of A1 in one `checkSum`, 9.6·10⁴ products: 10.8 s, 2.7 GB
  (1.6 GB of it the import). So 10⁵ products per theorem is comfortable; the bridges (about 1.5 ms per table
  term) dominate.
- **Proof shape** (`QS/Proofs/CertA1.lean`): five check theorems; `a1_generic`, the whole argument over any
  commutative ℚ-algebra A with values `x`, `z` that agree under X91's alphabet (soundness of the sum and the four
  bridges, numerators = scale⁻¹ · value, the monomials evaluated, `linear_combination` after multiplying by the
  unit 49152·β²); then in `ChartRing` one `exact a1_generic (chartVal k) (chartSymbols k) …` with the chart lemmas
  of `QS/Lib/CertChart.lean` (`chart_pos`, `chart_neg`, `proj_specialize`, `coord_*_mul_inv`).

**The lesson (about 40 minutes).** Doing the algebra directly in `ChartRing` after the generic soundness lemmas
fails in the kernel ("deep recursion"; with `maxRecDepth` raised it went above 6 GB): the generic lemmas instantiate
`+`, `*`, numerals through `Ideal.Quotient.commRing`, simp's numerals come through `Ideal.Quotient.instRingQuotient`,
the elaborated statement through `Ideal.Quotient.semiring`; the elaborator unifies them, but the kernel then
unfolds the large numerals (49152, 196608, …) through ℂ and ℝ. Keep every step with numerals in a lemma over a
variable ring, and touch `ChartRing` only to instantiate it.

## 4. What a certificate lane needs

- **Template**: tables that a statement names in a data file of their own (`CertA1Table.lean`), check data
  apart. Copy `lean/gen/cert_a1.py` (generator: reads the rows, builds tables, packed copies and cofactors,
  emulates every kernel check exactly with `lean/gen/certfmt.py` before writing), `QS/Statements/CertA1.lean`
  (statement in `ChartRing`, rows as `proj (specialize k T)`), `QS/Proofs/CertA1.lean` (checks; one generic lemma;
  one line in `ChartRing`). English first, register rows (`careful` for statements; data rows with command and
  sha256).
- **Encoding**: `certfmt.encode(poly, depth)` (scale, sorted terms at β^depth); `certfmt.lit` raw literals
  (`Int.ofNat (nat_lit …)`, `nat_lit …`); chunks of 256 terms (`List.flatten`). Cofactors with few terms may be
  ordinary numerals (the proof rewrites their monomials with `mono_eq_prod_of_lt` and `simp [digit, chartVal]`).
- **Sizes**: at most about 10⁵ products per `checkSum` theorem (10.8 s, 2.7 GB measured); one `checkTable` per
  table (≈1.5 ms per term; 10⁴ terms ≈ 15 s); data files below 2 MB (split rows and tables into two files); one
  Lean process at 6 GB holds a file with five such checks (4.0 GB).
- **Derivation steps** (`checkDeriv`): the components are X91's field tables times β/xⱼ (j = t, c, d) or β
  (j = a, u, v, η), times a common integer σ (512 for X91's D); `QS.CertDeriv_witness_chart` and its proof are the
  worked example of meeting the hypotheses at the chart (`D_coord` in `QS/Lib/CertChart.lean`).
- **β must be a unit** of the target ring: at the chart a monomial in t, c, d only.
- **Not done here**: the other three identities of Theorem A (A2-A4 use D R1, D R2: a `checkDeriv` per derivative
  plus a `checkSum`; the same template), and S5's other kinds (the format covers them; `design.md`, inventory).

## 5. What is left for M167-b (determinants, resultants, integer minors)

Nothing in the format has to change (`design.md`, Extensions): a new checker with its own soundness statement over
the same `CPoly` and `eval`. An elimination or determinant checker targets `Matrix.det` over ℤ, `ZMod p` or
`MvPolynomial ℕ ℤ` and meets this format through `eval` (entries evaluated, then the determinant). Open for M167-b:
the kernel cost of integer determinants and resultants (M153's Rel steps), which nothing here measures; the same
`List.rec` style and the instance-path lesson above apply. Reduction mod p is already this soundness at
`A = ZMod p`.

## What failed, what is open, what next

- Failed (scope: `ChartRing`, Lean 4 kernel, this Mathlib): algebra with large numerals on terms whose instance
  paths differ (section 3). Not a soundness issue; avoided by the generic lemma.
- Evidence: every result above is a Lean proof checked by `lean/check.sh` (kernel); the data are reproducible from
  the generators (register rows give command and sha256). No unfinished runs, no cluster requests.
- Next, in order of value: (1) A2-A4 of Theorem A by the same template with `checkDeriv` for D R1, D R2 (each
  identity about 1-2 h of a lane once the derivative data are generated; the δ hypotheses are met as in
  `QS.CertDeriv_witness_chart`); (2) the row layer as chunked theorems (M167-c), which this format now supports
  without change; (3) M167-b's determinant checker, whose cost is the open question.

## Files

`swarm/M169/design.md`, `NOTES.md`, `result.md`; `lean/statements/CertSound.md`, `CertA1.md`;
`lean/QS/Defs/CertPoly.lean`, `CertCheck.lean`, `CertTable.lean`, `CertChart.lean`; `lean/QS/Statements/Cert*.lean`
(17); `lean/QS/Proofs/Cert*.lean` (17); `lean/QS/Lib/CertSum.lean`, `CertTable.lean`, `CertDeriv.lean`,
`CertChart.lean`; `lean/QS/Data/CertWitness.lean`, `CertA1Table.lean`, `CertA1Rows.lean`, `CertA1.lean`; `lean/gen/certfmt.py`,
`cert_witness.py`, `cert_a1.py`.
