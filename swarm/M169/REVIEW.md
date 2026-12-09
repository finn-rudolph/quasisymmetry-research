Last updated 2026-12-09 13:50 EST (re-checks appended) by the careful statement referee of M169 (Claude Opus 5.5, cores 8-11, 4 GB)

# M169 review: the statements of the certificate checker

Scope: lane commit ab7a432 (`rules/lean/STATEMENT_REFEREE_CAREFUL.md`). `QS/Defs/CertPoly.lean`, `CertCheck.lean`,
`CertTable.lean`, `CertChart.lean`; `QS/Statements/CertSumSound.lean`, `CertDerivSound.lean`, `CertTableSound.lean`
and the seven witnesses `Cert*_witness_*.lean`; `lean/statements/CertSound.md`; the rows `draft M169` of
`lean/STATEMENTS.md`; `QS/Data/CertWitness.lean` and `lean/gen/cert_witness.py`, `certfmt.py`. Read after the blind
step: `swarm/M169/BRIEF.md`, `design.md`, `NOTES.md`; M167 `REVIEW.md` Errors 1 and `review/controls.py`; X91's
frozen `TStarTerms`, `TStarChart`, `TStarSystem`, `Data/TStar4.lean`. Not reviewed: the proofs (`QS/Proofs/Cert*`,
`QS/Lib/Cert*`), which the check covers, and the lane's uncommitted stage-4 files (`CertA1*`, `QS/Lib/CertChart.lean`).

My files (`swarm/M169/review/`): `back_translation.md` (blind step, 12:52, before any source); `blind/` (the
packet); `check_ab7a432.txt`; `data_check.py` and `data_check.txt`; `referee_tests.lean.txt` with its log
(controls and the chart's letters); `referee_template.lean.txt` with its log; `referee_chart_witness.lean.txt` with
its log (a proof of the proposed `CertDeriv_witness_chart`); `regen/` (the generator copy and the sha256).

**Headline.** The three soundness statements say exactly what a verified checker should: `check … = true` implies the
identity itself in every commutative ring at every point, with no range hypothesis; the only hypotheses are the
Boolean and, for derivations and tables, the values of δ and of the letters. They are proved, with the three
standard axioms only. The witnesses meet the Boolean hypotheses with real data (I checked the data against X91's
frozen tables with my own parser and arithmetic) and show the checker is not constant. All FAITHFUL. Two witnesses
are missing: none shows that the ring-side hypotheses (the values of δ, the letters) can hold at X91's chart, which
`rules/lean/STATEMENT_LANE.md` l. 23-24 asks for ("a strong hypothesis can hold"; the zero ring meets them only
trivially). I propose two (E1, E2, exact text below) and proved both in scratch at ab7a432, so they cost the lane a
copy.

## Verdicts

| Statement / file | Verdict |
|---|---|
| `QS.CertSumSound` | FAITHFUL |
| `QS.CertDerivSound` | FAITHFUL; its witnesses incomplete: add E2 (the δ hypotheses at the chart) |
| `QS.CertTableSound` | FAITHFUL; its witnesses incomplete: add E1 (the letter hypotheses at the chart) |
| `QS.CertSum_witness_accept` | FAITHFUL (A1L2: the identity checked independently) |
| `QS.CertSum_witness_control` | FAITHFUL |
| `QS.CertSum_witness_carry` | FAITHFUL (M167's construction, minimal codes; literal codes optional: E3) |
| `QS.CertDeriv_witness_accept` | FAITHFUL (a real step of X91's D: checked against the frozen tables) |
| `QS.CertDeriv_witness_control` | FAITHFUL |
| `QS.CertTable_witness_accept` | FAITHFUL |
| `QS.CertTable_witness_control` | FAITHFUL |
| `QS/Defs/CertPoly.lean` (careful) | FAITHFUL |
| `QS/Defs/CertCheck.lean`, `CertTable.lean` (light) | Correct as registered: a checker enters a statement only through `= true`, so soundness (proved) makes any checker safe; too strict a checker would make the statements vacuous, and the accept witnesses exclude that |
| `QS/Defs/CertChart.lean` (light) | Correct: the variables and the 24 letters go to the right elements of `ChartRing` (proved in scratch) |
| `QS/Data/CertWitness.lean` | Reproduced: sha256 `7ff85ebf…dc66f`, as in the register |
| `lean/statements/CertSound.md` | FAITHFUL; wording edits optional (E5) |

### 1. `QS.CertSumSound`
For pairs `(q_i, X_i)` accepted by `checkSum`, `Σ eval x q_i · eval x X_i = 0` in every `CommRing A : Type` at every
`x : ℕ → A`, i.e. `Σ q_i X_i = 0` in `ℤ[x_0, x_1, …]`. English statement 1 says the same. The no-carry condition
(M167 Errors 1) is a conjunct of `checkSum` (`pairsOk`: digitwise sum of the bitwise OR of all codes of each factor
< 256), not a hypothesis. It is the identity in the ring, not a weaker conclusion.

### 2. `QS.CertDerivSound`
For `B, k, comps, P, Q` accepted by `checkDeriv`, every `CommRing A`, `x`, and ℤ-derivation δ with
`eval x F_j = mono x (B ⊖ j) · δ(x_j)` for the listed `j` and `δ(x_j) = 0` for the others:
`eval x Q = β δ(eval x P) − k eval x P δ(β)`, `β = mono x B`. I re-derived it: `βδP − kPδβ = Σ_j δx_j (β∂_jP − k b_j
(β/x_j) P)`, which is `F_j ∂_jP` where `b_j = 0` and `F_j (x_j∂_jP − k b_j P)` where `b_j ≥ 1`, exactly what
`derivVar` computes; strictly increasing indices (checked by `compsOk`) prevent a component counted twice. No
borrow can occur (terms with digit 0 are dropped before `m − 256^j`), and carries are refused (`compsOk`'s
`noCarry`). English "δ additive with Leibniz" vs Lean `Derivation ℤ A A`: equivalent (ℤ-linearity and `δ1 = 0`
follow). Harmless.

### 3. `QS.CertTableSound`
For `alph, s, c, T, P` accepted by `checkTable`, every `A, x, z` with `z_l = x_j` for letters mapped to
`(j, false)` and `x_j z_l = 1` for `(j, true)`: `eval x P = c · mono x s · T.numerator z`. The decoder refuses a
digit 255 before an increment and a digit 0 before a decrement, and words of more than 64 letters. The conclusion
has `numerator`, not `T.eval`: the scale is applied in the certificate theorem (ambiguity A1).

### The points the prompt names
- **Meaning vs X91.** A CertPoly means an integer polynomial in `x_0, x_1, …` (exponents ≤ 255), evaluated in any
  commutative ring. X91's `TermTable.eval = scale · numerator` in a ℚ-algebra, with Laurent letters. The bridge is
  statement 3 at `(x91Alph, chartVal k, chartSymbols k)` plus `proj (specialize k T) = scale · numerator (chartSymbols
  k)` (a lemma in the lane's uncommitted `QS/Lib/CertChart.lean`; I reproved it in scratch). Every scale in X91's
  `Data/TStar4.lean` is `1/n` (1, 32, 512, 64, 1024, 196608), so an integer `c` suffices. The meaning is the one
  `ChartRing` needs.
- **Range conditions in the checker.** None of the three statements has a range hypothesis, and all three are
  proved: every range condition is checked (or impossible by construction) inside the Boolean. My controls
  (`referee_tests.lean.txt`, all `decide +kernel`, all as expected): the table refuses an inverse letter on a digit 0
  (`256 − 1` would read `x_1·t^{−1}` as `x_0^{255}`) and a letter on a digit 255; the derivative refuses a carry
  between `P` and a component (`x_0^{250}·11x_0^{10}` packed as `x_0^4x_1`) and a repeated index; the honest variants
  pass, the Euler branch included.
- **The witnesses.** The accept witnesses meet the Boolean hypotheses with real data (`data_check.txt`, my own
  parser of both Lean files, no `laurent.py`, no `certfmt.py`): A1L2's `Σ q_i X_i = 0` holds in exponent tuples (89
  products, largest digit sum 37); `d30_F_j = 512 · D_j · β/x_j` (j = t, c, d) or `512 · D_j · β` with X91's frozen
  `D_t … D_e`; `d30_P = 128 · β · (30 terms of R1_W12)`; `d30_Q = β² · 512 · D(d30_P/β)` with D from X91's tables;
  `r0 = β · numerator(R0_Xi)`. Each control changes one coefficient, and the sum is then nonzero. The carry witness:
  the packed sum cancels, so only `noCarry` can reject it; M167's literal `ctl_carry` codes (`controls.py` l. 46-49)
  are rejected too (my scratch). The Euler branch (`B` on t, c, d) and the ∂ branch (a, u, v, η) and `k = 1` are all
  exercised by the derivation witness.
- **`chartVal` / `chartSymbols`.** Variables 0-6 ↦ `coord t, c, d, a, u, v, η`; 7-20 ↦ `algebraMap ℂ` of
  `dl, hF, hFF, hFFF, hFFFF, omF, omG, lFF, lFG, lGG, mFFF, mFFG, mFGG, mGGG`, the order of X91's `symbols`; ≥ 21 ↦ 0.
  `chartSymbols k` is X91's `symbols` at `coord`, `proj (xi i)`, `algebraMap ℂ`, i.e. `proj ∘` the symbols of X91's
  `specialize`. Under `x91Alph` (letters 0-6 ↦ `(l, false)`, 7-9 ↦ `(0..2, true)`, 10-23 ↦ `(l − 3, false)`) both
  hypotheses of statement 3 hold at every `k`: proved in `referee_tests.lean.txt` (`fin_cases`), using
  `t·ξ_0 = c·ξ_1 = d·ξ_2 = 1` in `ChartRing` (`position = [t, c, d]`).
- **The template** (design "For the user" 5, "The bridge to X91"). Sound, and it goes through at ab7a432:
  `δ = 512 • (D k).restrictScalars ℤ` kills `chartVal k j` for `j ≥ 7` (proved, `referee_template.lean.txt`); the
  seven components of the derivation witness are `checkTable` copies of X91's `D_j` at shift `dropVar B j` with
  factor 512, 512, 512, 512, 16, 16, 1 (`decide +kernel`, same file); and the full chart hypotheses of statement 2
  for the witness's components follow (`referee_chart_witness.lean.txt`, about 90 lines, standard axioms). Dividing
  out at the end is `IsUnit β`: valid for β supported on variables 0-2 only (t, c, d are units of `ChartRing`;
  a, u, v, η are not, and a constant can be 0). `CertSound.md` says "β in the variables that are units"; the design's
  item 5 says only "the units divided out" (E6). Depth bookkeeping (all products of a sum at one power of β) is
  enforced by Lean when the certificate theorem is proved: a wrong template fails to prove, it cannot prove a
  false theorem.

## Differences source / English / Lean

1. Brief: witnesses reject "`ctl_carry`"; the lane's witness uses the same construction with minimal codes
   (`x_0^{250}·x_0^{10}` vs `x_0^4x_1`), not M167's data (`t^{234}·t^{−6}` vs `t^{−15}·t^{−13}c` at bias 16). Same
   mechanism (a digit-0 carry 250 + 10 into digit 1). Harmless; the English text says "the construction of", so
   flagged. Literal codes: E3.
2. Brief: "the bridge … from your derivation to X91's `chartDerivation`" and "the bridge to ChartRing guards against
   [a weak conclusion]". At ab7a432 no statement or committed lemma reaches `ChartRing`; the chart lemmas are in the
   lane's uncommitted stage-4 file. Not an error in the statements (they are general, the chart is an instance), but
   the hypotheses are witnessed only on the Boolean side. E1, E2. Not flagged by the lane as a gap.
3. `CertSound.md`, CertDeriv witness: "the derivative under D … with the components of D taken from the frozen data".
   The generator computes them from M146's `field.txt` (not from X91's Lean file), and δ is 512·D. They coincide
   with X91's frozen `D_t … D_e` (my check), so the sentence is true. Harmless; precision E5.
4. `design.md` names one file `QS/Statements/CertSound.lean`; there are three. "For the user" 2 says the checker
   "never subtracts codes for t, c, d"; the bridge's decoder does subtract, after checking the digit. Harmless (E6).
5. English `mono = ∏_{i≥0}` vs Lean `∏_{i<m}`: equal, since `m < 256^m` (both say why). Harmless.
6. The docstrings give file and section but no graph id (`lean/README.md`, Statements are closed): there is no graph
   node for this tooling. Harmless.

## Proposed edits

E1 and E2 are required by `rules/lean/STATEMENT_LANE.md` l. 23-24 (both proved in my scratch at ab7a432); E3-E6
are optional.

**E1. New witness `QS/Statements/CertTable_witness_chart.lean`** (proof: `fun k => ⟨chart_pos k, chart_neg k⟩` with
the lane's `QS/Lib/CertChart.lean`):
```lean
module

public import QS.Defs.CertChart
public import QS.Defs.CertTable

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertTableSound` (`lean/statements/CertSound.md`, Witnesses): at all complex constants `k`,
the chart values `chartVal k` and X91's letters at the chart `chartSymbols k` meet its two hypotheses under
X91's alphabet `x91Alph`, so the statement applies in `ChartRing`. -/
def CertTable_witness_chart : Prop :=
  ∀ k : TStar.Constants ℂ,
    (∀ (l : Fin 24) (j : ℕ), x91Alph[(l : ℕ)]? = some (j, false) → chartSymbols k l = chartVal k j) ∧
    (∀ (l : Fin 24) (j : ℕ), x91Alph[(l : ℕ)]? = some (j, true) → chartVal k j * chartSymbols k l = 1)

end QS
```

**E2. New witness `QS/Statements/CertDeriv_witness_chart.lean`** (proof: `referee_chart_witness.lean.txt`: seven
`checkTable` calls by `decide +kernel`, `CertTableSound.proof`, `proj_specialize`, `chartDerivation_coord`):
```lean
module

public import QS.Defs.CertChart
public import QS.Defs.TStarSystem
public import QS.Data.CertWitness
public import Mathlib.RingTheory.Derivation.Basic

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertDerivSound` (`lean/statements/CertSound.md`, Witnesses): at all complex constants `k`,
the components of the accepted derivation step (`QS.CertDeriv_witness_accept`) meet its two hypotheses for
`δ = 512 • D k` (X91's derivation over ℤ) at `x = chartVal k`: the accepted step is a step of X91's `D`. -/
def CertDeriv_witness_chart : Prop :=
  ∀ k : TStar.Constants ℂ,
    (∀ c ∈ Witness.d30_comps, eval (chartVal k) c.2 =
      mono (chartVal k) (dropVar Witness.d30_B c.1) *
        ((512 : ℤ) • (TStar.D k).restrictScalars ℤ) (chartVal k c.1)) ∧
    (∀ j, j ∉ Witness.d30_comps.map Prod.fst →
      ((512 : ℤ) • (TStar.D k).restrictScalars ℤ) (chartVal k j) = 0)

end QS
```
With E1 and E2: rows `draft M169` in `lean/STATEMENTS.md` (careful; source `lean/statements/CertSound.md`,
Witnesses), and in `CertSound.md`, Witnesses, after the CertDeriv bullet:
> - **`QS.CertTable_witness_chart`.** At all complex constants $k$, the chart values (`chartVal k`: $t,c,d,a,u,v,\eta$
>   and the fourteen constants) and X91's letters at the chart (`chartSymbols k`) meet the two hypotheses of
>   statement 3 under X91's alphabet: statement 3 applies in `ChartRing`.
> - **`QS.CertDeriv_witness_chart`.** At all complex constants $k$, the components of the accepted derivation step
>   meet the two hypotheses of statement 2 for $\delta=512\,D_k$ (X91's derivation, over $\mathbb Z$) at
>   $x=$ `chartVal k`: the accepted step is a step of $D$, and statement 2 is not true merely because its hypotheses
>   on $\delta$ cannot be met.

If `CertChart.lean` then enters statements, its row can stay light: an error there makes a proof fail, never a
statement false.

**E3 (optional). M167's `ctl_carry` with its own codes.** In `lean/gen/cert_witness.py`, after `carry`:
```python
    # M167's ctl_carry itself (swarm/M167/review/controls.py l. 46-49): fields t, c, d at bias 16
    x, qc = 10 + (16 << 8) + (16 << 16), 250 + (16 << 8) + (16 << 16)   # X = t^-6, q = t^234
    y, rc = 3 + (17 << 8) + (16 << 16), 1 + (16 << 8) + (16 << 16)      # Y = t^-13 c, r = -t^-15
    ctl = [([(1, qc)], [(1, x)]), ([(-1, rc)], [(1, y)])]
    assert qc + x == rc + y and not cf.check_sum(ctl)
```
written as `def ctl_carry : List (CPoly × CPoly)`, and a witness `QS.CertSum_witness_ctl_carry : checkSum
Witness.ctl_carry = false` (it holds: `referee_tests.lean.txt`). Then the brief's "rejects `ctl_carry`" is literal.

**E4 (optional). Controls of the other refusals**, as witnesses (each `decide +kernel`, each `false` in my scratch):
`checkTable [(0, true)] 256 1 ⟨1, [[(1, 1)]]⟩ [(1, 255)]` (borrow), `checkDeriv 0 0 [(0, [(1, 250)])] [(1, 11)]
[(11, 260)]` (carry in a derivative), `checkDeriv 0 0 [(0, [(1, 0)]), (0, [(1, 0)])] [(1, 1)] [(2, 0)]` (repeated
index). Not needed for soundness (proved); they document what the checker refuses.

**E5 (optional), `CertSound.md`, CertDeriv witness:** "with the components of $D$ taken from the frozen data" →
"with $\delta=512\,D$, the components $512\,D_j\beta/x_j$ ($j=t,c,d$) and $512\,D_j\beta$ ($j=a,u,v,\eta$) agreeing
with X91's frozen tables $D_t,\dots,D_\eta$".

**E6 (optional), `design.md`:** "For the user" 5: "then the units divided out" → "then $\beta^N$ divided out, which
needs $\beta$ a unit of the target ring: at the chart, a monomial in variables 0-2 only ($t, c, d$); $a, u, v,
\eta$ and the constants are not units". "For the user" 2: "never subtracts codes for t, c, d" → "the sum and
derivative checks never subtract codes; only the bridge's decoder does, after checking the digit". The soundness
section: `QS/Statements/CertSound.lean` → the three files `CertSumSound`, `CertDerivSound`, `CertTableSound`.

## Ambiguities for the user

- **A1. Tables' scale.** `CertTableSound` concludes with `T.numerator`, the scale handled by the certificate
  theorem (`proj (specialize k T) = scale · numerator`), vs a statement with `T.eval` and a rational `c`.
  Recommend: keep (integer `c` keeps the checker in ℤ; all X91 scales are `1/n`).
- **A2. The carry witness.** Minimal construction (as is) vs M167's literal `ctl_carry` codes. Recommend: add the
  literal one (E3), keep the minimal.
- **A3. When to add E1-E2.** Now, before the statements are frozen, vs with the first real certificate (`CertA1`),
  which exercises the same path. Recommend: now; the rule asks for them with the statements, every later
  certificate lane copies the template, and the proofs exist.

## The check

`lean/check.sh` on ab7a432 (a clean `git archive` export in my scratchpad, the lane's `.lake/packages` linked: the
lane's worktree has uncommitted stage-4 files): **PASS**. 30 rows, 15 frozen, hashes match; 0 forbidden
constructs; build exit 0 (`sorry` only in the frozen `QS.N.proof` and `QS.TStar4.proof`); 1132 declarations,
axioms only `propext`, `Classical.choice`, `Quot.sound`. All ten M169 `X.proof` proved, no `sorry`
(`check_ab7a432.txt`). `#print axioms` of the three soundness proofs: the three standard axioms;
`CertSum_witness_carry.proof`: `[propext]`. Generator rerun (a copy writing to `review/regen/`): sha256
`7ff85ebf045a0168b399bb7923fa6741b826012804c946e5aa20a1d6754dc66f`, equal to the register row and the lane's file.

## Relation to the graph and other lanes

- No fact of the graph changes (tooling).
- M167 REVIEW Errors 1 (the carry gap): closed for M169's checker: `CertSumSound` and `CertDerivSound` are proved
  with no range hypothesis, and M167's literal `ctl_carry` is rejected. M167's pilot files are unchanged.
- X91's frozen (T*_4) data: untouched. The bridge works on `R0_Xi` (lane witness) and on `D_t … D_e` (my scratch);
  the witness data agree with the frozen tables (`data_check.txt`).
- Later certificate lanes: the template is sound, conditions as above (β on t, c, d only; scale via
  `proj_specialize`). The chart lemmas they need are in the lane's uncommitted `QS/Lib/CertChart.lean`.

## Re-check (9 Dec 13:23 EST): ab7a432..7537351, and the light review of `QS.CertA1`

Diff read: `git diff ab7a432 7537351 -- lean/ swarm/M169/design.md` (English e4aadc1, Lean 7537351). New evidence
in `review/`: `check_7537351.txt`, `a1_check.py` / `a1_check.txt`, `regen2/` (generator copies, sha256).

### 1. The edits
- **E1, E2:** `CertTable_witness_chart` and `CertDeriv_witness_chart` are my text verbatim (statement, imports,
  docstring); register rows careful, `draft M169`; `CertSound.md` bullets as proposed. FAITHFUL, proved.
- **E3:** `Witness.ctl_carry` has M167's own codes: 1052922 = 250 + 16·256 + 16·256², 1052682 = 10 + …, 1052673 =
  1 + …, 1052931 = 3 + 17·256 + 16·256² (`controls.py` l. 46-49), and the generator asserts `qc + x = rc + y` and
  rejection. `CertSum_witness_ctl_carry : checkSum Witness.ctl_carry = false`: FAITHFUL, proved.
- **E4:** `CertTable_witness_borrow`, `CertDeriv_witness_carry`, `CertDeriv_witness_repeat` are my three controls
  verbatim, with English text that matches them. FAITHFUL, proved.
- **E5:** applied (δ = 512 D, the components agreeing with X91's `D_t … D_η`). **E6:** applied, all three parts.
- `CertChart.lean`'s row now says it enters the two chart witnesses, light: right.
- The data: `CertWitness.lean` regenerated through a copy of the generator at 7537351: sha256
  `92cdc9d9…110750`, equal to the new register row; the diff to ab7a432 is only `ctl_carry`.
- No other change to the statements, definitions or English of ab7a432.

### 2. `QS.CertA1` (light review)
**FAITHFUL.** For every `k : Constants ℂ`, in `ChartRing`:
`proj (specialize k R4_H13) = 4·ξ₀·row k 3 + t·c·row k 1 − (−2cd + cu − (k.dl·k.omG/6))·row k 0`. This is M163's
Theorem A, first identity, with `τ₁ = −2cd + cu − δω_G/6` (`result.md` l. 52-65; `dl` = δ, M146 README l. 18):
`ξ₀ = 1/t` (`position 0 = t`), `row k 3, 1, 0` = X91's `R3_H04`, `R1_W12`, `R0_Xi`. No hypothesis, no junk
value (the division by 6 is in ℂ). Remarks, none an error:
- The source is an identity over ℚ[constants]; the statement is its value at every complex k. Because it holds at
  every point of ℂ^14 and both sides are polynomial in the constants, it is equivalent, not weaker. `ChartRing` also
  inverts c and d (the English says so); harmless.
- R4 is not frozen data: the new table `Cert.A1.R4_H13` of `QS/Data/CertA1.lean`. Checked with my own word
  decoder and the Singular parser of M167's referee (not `laurent.py`): its scale times numerator is the row
  `R4_H13` of `rows_chart.txt`, term by term (9382 terms); X91's `R0_Xi`, `R1_W12`, `R3_H04` likewise
  (`a1_check.txt`). In any case the proved identity determines R4 from the frozen rows.
- It is the full A1 (M167's A1L4): 24012 products, one `checkSum` and four `checkTable` bridges.
- The data reproduce: `cert_a1.py` through a copy (outputs redirected): `CertA1.lean` sha256 `884b7fb0…44ef184a`,
  `CertA1Rows.lean` `28f858fa…333a06af4`, both equal to the register rows.

**As the template for later certificate lanes: yes.** The statement names only X91's objects (`row k j`,
`proj (specialize k T)`, `coord`, `xi`, `algebraMap ℂ`), never a `CPoly`, `chartVal` or a check; the proof is
kernel checks, then the soundness theorems, then the bridge lemmas, then one cancellation of the unit
`49152·(tcd)^32`, done over a generic ℚ-algebra (`a1_generic`) and instantiated at the end. One point for the user:

- **A4. Where a table that a statement names lives.** `R4_H13` enters a careful statement, but it sits in
  `QS/Data/CertA1.lean` beside the check data (`X4`, the cofactors), with a light row. Readings: (a) as is; (b)
  statement-named tables in their own data file, frozen with the statement (as X91's `Data/TStar4.lean`; the
  design's item 6 plans `TStarRows8` for R4..R7). Recommend (b) before any freeze, and as the template: freezing
  `CertA1.lean` as it is would also freeze the check data.

### 3. The check
`lean/check.sh` on a clean export of 7537351, `SW_MEM_GB=5`, with every `Cert*` build artifact deleted first, so
that all 45 Cert modules were rebuilt and kernel-checked here (`QS.Proofs.CertA1` 38 s, `Data.CertA1Rows` 21 s):
**PASS**. 39 rows, 15 frozen, hashes match; 0 forbidden constructs; build exit 0, `sorry` only in the frozen
`QS.N.proof` and `QS.TStar4.proof`; 1365 declarations, axioms only `propext`, `Classical.choice`, `Quot.sound`;
all 17 M169 `X.proof` proved, `QS.CertA1.proof` included. (At ab7a432 the check reused the lane's built files.
This run rebuilt every Cert module of ab7a432 too; of those, only `QS/Data/CertWitness.lean` changed since, by
the added `ctl_carry`.)

## Re-check 2 (9 Dec 13:50 EST): 7537351..0caf34c, the table R4 in a file of its own (A4, option b)

Diff read: `git diff 7537351 0caf34c -- lean/` (no change to `lean/` after 0caf34c up to the lane's last commit
427169e). New evidence: `review/check_0caf34c.txt`, `review/regen3/`, `review/a1_check.py` now reading
`CertA1Table.lean` (rerun: `a1_check.txt`, all PASS).

1. **The diff.** `QS.CertA1`: only the import (`QS.Data.CertA1` → `QS.Data.CertA1Table`) and the file named in the
   docstring change; the body is unchanged, and the table keeps its name `QS.Cert.A1.R4_H13`. The table is the same
   text: the block `R4_H13_terms0` … `def R4_H13 : TStar.TermTable … chunks := […]` of the old `CertA1.lean` and
   of the new `CertA1Table.lean` are identical strings (522 575 characters); it is gone from `CertA1.lean`, whose
   43 remaining definitions (`X4` and its chunks, `q4`, `q3`, `q1`, `q0`, `a1`) are unchanged. The proof only
   gains `import QS.Data.CertA1`. `CertA1.md` names the new file. Register: `CertA1Table.lean` careful (enters
   `QS.CertA1`; to be frozen with it), `CertA1.lean` light (check data), `CertA1Rows.lean` unchanged: right.
   Still **FAITHFUL**; A4 resolved.
2. **The data.** `cert_a1.py` at 0caf34c, through a copy (outputs redirected): `CertA1Table.lean` `b6fa6df4…a804d7`,
   `CertA1.lean` `efc98510…2bf2d9`, `CertA1Rows.lean` `28f858fa…3a06af4`: all three equal to the lane's files and to
   the register rows. The table equals the row `R4_H13` of `rows_chart.txt` term by term (`a1_check.txt`).
3. **The check** on a clean export of 0caf34c, `SW_MEM_GB=5`, every `Cert*` build artifact deleted first (all 46
   Cert modules rebuilt and kernel-checked here; `QS.Proofs.CertA1` 36 s): **PASS**. 40 rows, 15 frozen, hashes
   match; 0 forbidden constructs; build exit 0, `sorry` only in the frozen `QS.N.proof` and `QS.TStar4.proof`;
   1366 declarations, axioms only `propext`, `Classical.choice`, `Quot.sound`; all 17 M169 `X.proof` proved.
