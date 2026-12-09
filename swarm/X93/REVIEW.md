# X93 light statement review

Referee: light statement referee (Claude Opus 5.5), 9 Dec. Branch X93 at `268b6f6`. Rules: `rules/lean/STATEMENT_REFEREE_LIGHT.md`.
Read: `lean/statements/CertBranchSound.md`, `QS/Defs/CertBranchPoly.lean`, `QS/Defs/CertBranch.lean`, the six statements and
their proof files, both data files and generators, `swarm/X93/result.md`, M169's `CertPoly.lean`, `CertCheck.lean`,
`CertSumSound.lean`, `CertA1.lean`, `swarm/M152/FORMAT.md` and `check.py` (steps), `swarm/M155/check.py` (steps, split, unit),
`rounds/R19/formalization_plan/certificates.md` (kinds 5, 6). Scratch: `swarm/X93/review/`.

## Verdicts

| Statement or file | Verdict |
|---|---|
| `QS.CertBranchSound` | **FAITHFUL.** I believe it is **true as stated** (sketch below). |
| `QS/Defs/CertBranchPoly.lean`, `QS/Defs/CertBranch.lean` | **FAITHFUL** to "Branches" and "Admitted steps" of the English text, step by step. |
| `QS.CertBranch_witness_identity` | **FAITHFUL.** The data match M152's JSON (spot-check below). The control fails only at the identity. |
| `QS.CertBranch_witness_unit` | **FAITHFUL.** The data match M155's JSON (spot-check below). |
| `QS.CertBranch_witness_steps` | **FAITHFUL.** The six trees use every step kind at least once. I traced each by hand, and each check holds. |
| `QS.CertBranch_witness_controls` | **FAITHFUL.** Each of the ten controls fails for the reason it claims (traced by hand, below). |
| `QS.CertBranch_witness_point` | **FAITHFUL.** It shows that the hypotheses of the soundness theorem can hold together with acceptance. |
| `QS/Data/CertBranchExamples.lean`, `QS/Data/CertBranchControls.lean` | Hashes match their register rows. Examples agree with the source JSON. |

**Edits required: none.** Optional edits are in the ambiguities.

## `QS.CertBranchSound`: reading and truth

**Reading.** For every certificate `c` with `check c = true`, every field `K : Type u` with `CharZero K`, and every
`x : ℕ → K`, suppose every input equation evaluates to 0 and every input hypothesis is nonzero. Then the result is `False`
(target `none`) or `eval x t = 0` (target `some t`). This matches the English text: the quantifier order is right, the
claim is in `Cert.eval`, and the statement has no division and no junk values. The certificate's polynomials are in
scope `c.arity` (checked by `check`), so the values of `x` at auxiliary indices are irrelevant. The statement is
universe-polymorphic (`.{u}`). M169 used `Type`; see the ambiguities.

**Why it is true.** Induction on the tree, with the field quantified *inside* the motive:
`checkTree tree st = true → ∀ K [Field K] [CharZero K] y, Sat st y → Claim st y`.
- `Sat st y`: every equation vanishes at `y`; for every hypothesis `(h, j)`, `eval y h * y j = 1`.
- `Claim st y`: `False` for target `none`, `eval y t = 0` for target `some t`.
- Syntactic invariant: every code of every equation, hypothesis and target is `< 256^st.arity`, and every inverse
  index is `< st.arity`. This is weaker than `inScope`, because derived polynomials such as `mulP` outputs are not
  canonical. It holds by construction: supplied data are `inScope`, and carry-checked products of in-scope polynomials
  stay in scope. So `Function.update y st.arity v` changes no old value.
- Root: take `y = x` on indices `< c.arity` and `1/hₖ(x)` at `c.arity + k`.

Each step against the source:

| Step | Why the child's claim gives the parent's |
|---|---|
| lincomb, divide, reduce, keep | Same point; each new equation vanishes. Divisors are unit products: nonzero integer times powers of hypotheses. `s > 0` and `c ≠ 0` survive in characteristic 0. `reduce` with `h = 0` is just `s f = r`, which is fine. |
| nonzeroDivisor, zeroNonzero, define | Extend `y` at the fresh index `st.arity`. `define` is sound because `b` is in the old scope (`circularDefinition` shows that the guard is needed). |
| pivot | **The point does not change.** At `y`, `D(y)·y_j = b(y)` and `pivotForm f (y) = D(y)^d f(y)`. That holds even without the independence checks, which are therefore conservative. Changed hypotheses get fresh inverses at fresh indices. Unchanged ones keep both polynomial and index. The target pulls back because `D(y) ≠ 0`. |
| normalize | **The point changes.** Pass to `L = AlgebraicClosure K`, which is in the same universe `u` and has characteristic 0. Pick `τ ≠ 0` with `τ^{w_j} = 1/y_j`, and set `y'_k = τ^{w_k} y_k` (zpow). Homogeneity of the equations gives vanishing at `y'`. `hasWeight ws (-w inv) g` gives `g(y')·y'_inv = g(y) y_inv = 1`. `y'_j = 1`, so `atOne j` does not change any value. The target is homogeneous of some weight `e`, so `t(y') = τ^e φ(t(y))`, which pulls back along the injective map `φ : K → L`. |
| factors | `s f = c ∏ h^e`, `c ≠ 0`: some `h(y) = 0`, and the children are matched one to one with the factors (nil case `fs.isEmpty`). |
| unit, identity | `s·1` or `s·t'` is a combination of generators that vanish at `y`, and `s ≠ 0` in `K`. |

The induction needs facts that M169 has already proved in `QS/Lib/CertSum.lean`:
- `checkSum_sound`;
- `eval_mulP`, which needs only `noCarry`;
- `eval_addP`, with no sortedness hypothesis;
- `eval_sumAll`, `eval_negP`, `mono_add`.

I found no accepted tree whose claim fails. I specifically checked a hypothesis that is exactly `x_j` and its own inverse, and
pivot or normalize on an old (inactive) inverse that still occurs in equations. I also checked `zeroNonzero` on 0 and
a zero factor coefficient or zero unit coefficient; `checkSum` rejects those anyway, because zero-coefficient terms
are never `isNil`.

**For the proof lane.**
- Quantify the field inside the induction, so that `normalize` can move to `AlgebraicClosure K`.
- State the scope invariant on codes, not with `inScope`.
- Pivot needs no change of point.
- Characteristic 0 is needed: the lane's example `2·1 = 1·2` closes `2 = 0`.

## Witnesses

- **Spot-check of the real data** (`review/spotcheck.py`, output `review/spotcheck.txt`; independent of
  `gen/cert_branch.py`: it decodes the Lean literals and parses the JSON with sympy).
  - M148 Prop. 2: Lean's `staticT3 = 384·T3` and `staticT5 = 64·T5`, where `T3`, `T5` are the JSON `expect` values. The
    target equals the JSON target. The cofactors are `−1` and `t²`, so the identity is exactly `64t²T5 − 384T3`. The
    control changes the `T3` cofactor `−1 → −2`.
  - M155 alt3: `altEq0` is `R2_W21[-3]`, the JSON split equation, and `1·altEq0 = −8·(9X0²+1)(583X0²−5)`. The factors equal the
    JSON factors. The hypotheses are `dl`, `X0`. The keep lists match the JSON names. Each Lean cofactor is proportional to its
    JSON cofactor, with equal term counts (82 per leaf). Both sums equal the stored scales.
  - The node inputs come from running M152's and M155's own checkers on the JSON prefix. They are not re-derived from
    the rows here; that is upstream (kinds 10, 11).
- **Controls** (traced by hand), each failing at the named guard and nowhere else:
  - `inexact`: the divide identity.
  - `missingChild`: the nil case.
  - `missingFactor`: the product.
  - `absentHyp`: the zero child has no `.hyp 0`. Its `define` keeps the cofactor in scope.
  - `wrongInverseWeight`: the inverse weight.
  - `inhomogeneousTarget`: target homogeneity. Without that guard it would close by `0 = 0`, which would be unsound.
  - `circularDefinition`: the scope of `b`.
  - `escapingInverse`: the root target's scope.
  - `carry`: the `128 + 128` digit.
  - `zeroScale`: `0 < s`.

  Four of them guard real soundness holes: `inhomogeneousTarget`, `circularDefinition`, `escapingInverse` and `carry`.
- **Nonvacuity.** `pointed` is accepted, and `x ≡ 1` over ℚ satisfies its equation `x² − x`, its hypothesis `x ≠ 0` and
  its target `x − 1`. So the soundness hypothesis is satisfiable, and the conclusion is not trivial: it says
  `x² = x, x ≠ 0 ⇒ x = 1`.
- **Limitation, not a defect.** Pivot, normalize, define, reduce and lincomb are exercised only on toy data. No real
  pivot chain (M155's 14 pivots with `strip_units`) is accepted yet. The first certificate lane that translates one
  will test the scale conventions below.

## Usability for later certificate theorems

The pattern is the one used for `QS.CertA1`:
1. Prove `check cert = true` by `decide +kernel`.
2. Apply `CertBranchSound.proof` at `K = ℂ` (or ℝ, ℚ, a function field), with `x` the point.
3. Discharge `Cert.eval x f = (the problem's polynomial at the point)` by a decode lemma per data file. This is the same
   obligation CertA1 has with X91's rows.

The conclusion is pointwise (`False` or a vanishing), which is the right form for case-split certificates. Translation
costs for later lanes (all documented by X93):
- Input equations may not mention the fresh inverse slots. Chart inverse pairs `(t, ti)` enter as ordinary coordinates,
  with an input equation `t·ti − 1`, plus `t ≠ 0` as an input hypothesis if `t` is used as a unit.
- M152 checks static identities after Laurent normalization (`laurent_normalize`). Lean needs those pair equations as
  generators.
- The Lean pivot multiplies by the whole `D^d`, including its integer factor, where M152 uses `m^d`. A generator must
  rescale later stored data.
- One target per certificate.

## Ambiguities for the user (one line each)

1. **Field class:** all characteristic-0 fields (as drafted) or ℂ only. **Keep:** ℝ, ℚ and function fields need it, and it costs only the algebraic-closure step in `normalize`.
2. **Universe:** `K : Type u` (as drafted) or `K : Type` as in M169's `CertSumSound`. Either is provable, because `AlgebraicClosure` stays in `Type u`. **Keep**, or align with M169 for uniformity.
3. **Normalize with a target:** Lean requires a homogeneous current target; M152 leaves the conclusion as a hand step. **Keep (sound).** The M148 Prop. 3 targets need a homogeneous lift or a certificate starting on the slice.
4. **One target fixed at the root:** a JSON tree with different identities at different leaves becomes one certificate per subtree. **Keep.**

## The check

`SW_CORES=0-3 SW_MEM_GB=5 swarm/sw lean X93 lean/check.sh`: **PASS** (log `review/check_out.txt`; the build was warm,
under a minute, and nothing ran out of memory).
- 70 rows, 47 frozen.
- 0 forbidden constructs.
- Build exit 0.
- 2126 declarations with allowed axioms.
- X93's five witnesses are proved; `QS.CertBranchSound.proof` is the only X93 `sorry`.

The scans and the demonstration below ran with the same 5 GB cap, and nothing ran out of memory.

## For other lanes

1. **M152/M155 Python `pivot`: a soundness gap that no current certificate hits.**
   - **The gap.** `check.py` (M152 l. 978, M155 l. 1572) transforms each hypothesis but keeps its old inverse symbol. At
     the point, the transformed hypothesis is `m^d·h`, so the generator `h'·i_h − 1` is wrong when the unit `m ≠ 1` and
     `i_h` is already pinned by an equation. A `zero_nonzero` split on a polynomial containing `i_h` pins it.
   - **Counterexample** (`review/pivot_demo.py`, output `review/pivot_demo.txt`; it drives both checkers' `run_steps`
     directly, without a chart). Branch `xy − 1 = 0, x ≠ 0 (ix), y ≠ 0`, claim `y − 1 = 0`, which is false at `(1/2, 2)`.
     - Split on `ix − y`.
     - Zero child: pivot `xy − 1` on `x` with unit `y`. Then `x ↦ 1` while keeping `ix`, and the identity
       `(ix − 1) − (ix − y) = y − 1` closes.
     - Nonzero child: an honest unit closing.
     - Both checkers ACCEPT.
   - **Scan** (`review/pivot_scan.py`, output `review/pivot_scan.txt`: every JSON in `swarm/M152/cert/` and
     `swarm/M155/cert/`). All 23 certificates PASS. Exactly 6 pivots change a hypothesis, all with unit `1`, so no
     existing certificate is affected and no graph node changes.
   - **Fix for the Python checkers:** in `pivot`, `need(m == 1 or all(h.degrees()[i] <= 0 for h, _ in nonzero.values()))`.
     All current certificates pass it. Alternatively, give each changed hypothesis a fresh inverse, as X93's Lean checker does.
2. **Proof lane for `QS.CertBranchSound`:** see the bullets after the step table (field quantified inside the
   induction, code-level scope invariant, no change of point in pivot).
