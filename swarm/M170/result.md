# M170 result: the core's parts in four-row ideal form

Lane M170 (Claude Fable 5.2), 9 Dec 2026, worktree `~/Code/mhd_wt/M170`, branch `M170`.

**Summary.** The three parts (T), (P4), (P5) of (T\*) and their composition are stated in Lean in the language of
prime ideals of X91's chart ring, with one new definition file. Their proofs are `sorry`, as a statement lane leaves
them. Two witnesses are stated and proved. `lean/check.sh` passes (`swarm/M170/check.txt`). As a test that the
parts fit their use, the composition `TCore → TCurve → TConstCurv → TStar4` is proved in Lean in the lane directory
(`swarm/M170/fit/TStar4OfParts.lean`, standard axioms only); in `QS/` it stays `sorry`. Memory: 5 GB was enough for
everything, the frozen data included.

## 1. The statements

| Lean name | file (under `lean/`) | source | English text | proof |
|---|---|---|---|---|
| `QS.TCore` | `QS/Statements/TCore.lean` | (T) at h_F ≠ 0, graph fact a282cf5c, guarded form; ideal form M156 (C4) (`swarm/M156/composition.tex` §1) | `statements/TCore.md` | `sorry` |
| `QS.TCurve` | `QS/Statements/TCurve.lean` | (P4), `statements/N_proof_nodes.md` §5 (c398917b in chart form; M156 (C5)) | `statements/TCurve.md` | `sorry` |
| `QS.TConstCurv` | `QS/Statements/TConstCurv.lean` | (P5), `statements/N_proof_nodes.md` §5 (90f798f4 in chart form) | `statements/TConstCurv.md` | `sorry` |
| `QS.TStar4OfParts` (light) | `QS/Statements/TStar4OfParts.lean` | `statements/N_proof_nodes.md` §5, "(T\*) is the conjunction of (P1)-(P5)"; M163 Lemma 1(a), (b) | docstring | `sorry` in `QS/`; proved in `swarm/M170/fit/` (§5) |
| `QS.TParts_witness_stationary` | `QS/Statements/TParts_witness_stationary.lean` | witness, `statements/TCore.md`, Witnesses | there | proved |
| `QS.TParts_witness_moving` | `QS/Statements/TParts_witness_moving.lean` | witness, `statements/TCore.md`, Witnesses | there | proved |

Definitions: `QS/Defs/TStarPrimes.lean` (the only new file in `QS/Defs/`), namespace `QS.TStar`:

    IsDStable k I  :=  ∀ f ∈ I, D k f ∈ I
    Moving k I     :=  ∃ i : Coord, D k (coord i) ∉ I
    ConstMod I f   :=  ∃ c : ℂ, f - algebraMap ℂ ChartRing c ∈ I
    trdegMod I     :=  Algebra.trdeg ℂ (FractionRing (ChartRing ⧸ I))      -- a Cardinal

The statements, every one beginning `∀ k : Constants ℂ, <guard> → ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I →
IsDStable k I →`:

    TCore       guard k.dl * k.hF ≠ 0    … → Moving k I → trdegMod I < 2
    TCurve      guard k.dl * k.hF ≠ 0    … → Moving k I → trdegMod I = 1 → ConstMod I (coord .t)
    TConstCurv  guard k.dl ≠ 0           … → ConstMod I (coord .t) → ¬ Moving k I
    TStar4OfParts  :=  TCore → TCurve → TConstCurv → TStar4

Names: the brief's proposals are kept. `trdegMod` is new (the plan left it unnamed); it parallels `ConstMod`. The
witnesses are named `TParts_witness_*` because each serves all three parts.

## 2. Readings, and which of them change what a theorem says

**Changes what the theorem says:**

1. **Four rows (all three parts; the brief's decision).** The sources assume the eight rows on S. The Lean
   hypothesis is `J k ≤ I` with the frozen four-row `J`. Every D-stable prime that contains the eight rows contains
   `J k`; the converse is M163's Theorem A.1, which is not proved in Lean. So each Lean part *implies* its source
   with no further input, and *follows from* its source only with Theorem A. Until Theorem A is in Lean, the parts
   are formally stronger than their sources. This is the form `TStar4` needs: `TStar4OfParts` uses no Theorem A.
2. **`TCurve` at δ h_F ≠ 0 (the brief's decision).** The source (P4) holds at δ ≠ 0. `TCurve` is weaker than (P4).
   Said in `TCurve.md`.
3. **(P5) in every dimension.** (P5) says "If t is constant on S, then D = 0 on S" with no condition on dim S.
   `TConstCurv` has none either. This is the reading the source's argument uses: in §5, (P1) bounds dim S only "if t
   is not constant on S", so an S of large dimension with t constant is excluded by (P5) alone. The composition
   `TStar4OfParts` uses `TConstCurv` only at transcendence degree 0 and 1 (`TCore` covers degree ≥ 2). If K2 finds
   the general form harder than the form for curves, `TConstCurv` could take the extra hypothesis `trdegMod I < 2`
   without loss for (T\*_4). I kept the source's form.
4. **(P5) without the standing hypothesis "D ≠ 0 on S".** §5 states the parts "for an irreducible D-invariant S ⊂ Z
   with D ≠ 0 on S", and (P5) concludes "D = 0 on S". Read literally this is a contradiction from S, that is: no
   moving S has t constant. `TConstCurv` says exactly this (`… → ConstMod I (coord .t) → ¬ Moving k I`).

**Do not change it:**

5. **Subvarieties as primes.** Irreducible closed S ⊂ U ↔ prime I = I(S); ℂ(S) = Frac(O/I); dim S = trdeg. This is
   M156's "ideal form (equivalent, by the Nullstellensatz and dim = trdeg)". No variety appears in Lean.
6. **"The rows hold on S" as `J k ≤ I`.** For a D-stable I this is "the four rows are in I"
   (`QS.TStar.J_le_iff_rows`, proved). I took `J k ≤ I`, as the brief and `TStar4` do.
7. **"D ≠ 0 on S" as `Moving`,** by the seven coordinates, as in the conclusion of `TStar4`. It is the same as "D
   does not map O into I" (`QS.TStar.moving_iff`, proved, for every ideal). That the induced derivation of O/I is
   zero exactly when its extension to Frac(O/I) is zero is said in `TCore.md` and not formalized (Mathlib has no
   induced derivation on a quotient or a fraction field; nothing here needs one).
8. **"t is constant on S" as t − λ ∈ I for a λ ∈ ℂ.** The other reading, "t is algebraic over ℂ in ℂ(S)", is the
   same for a prime I, since ℂ is algebraically closed.
9. **(T)'s conclusion as `trdegMod I < 2`** ("no S of dimension ≥ 2"), on cardinals; the same as `¬ 2 ≤ trdegMod I`.

## 3. How the Lean represents things (junk values)

- **`trdegMod`.** `FractionRing R` is `Localization (nonZeroDivisors R)`, defined for every commutative ring, and
  `Algebra.trdeg` (the supremum of the cardinalities of the algebraically independent subsets) for every algebra.
  So `trdegMod I` needs no `IsDomain` and no instance argument, which settles the plan's design point; primality is
  a plain hypothesis `I.IsPrime` in every statement and witness. For a prime I the ring is the fraction field of O/I
  and the value is the usual transcendence degree. For a non-prime I the value is that of the total ring of
  fractions, and for I = ⊤ it is 0 (`trdeg_eq_zero_of_not_injective`); no statement applies it there.
  `QS.TStar.trdegMod_eq_trdeg_quotient` (proved): for a prime I it equals `Algebra.trdeg ℂ (ChartRing ⧸ I)`, the
  degree of the domain itself.
- The `ℂ`-algebra structures on `ChartRing ⧸ I` and on its ring of fractions are found by instance search. They
  are the natural ones: the proofs of `trdegMod_eq_trdeg_quotient` and `constMod_of_trdegMod_eq_zero` use that
  ℂ → O/I → Frac(O/I) is a tower and that ℂ → O/I is the quotient of ℂ → O.
- The value is a `Cardinal`; `< 2`, `= 1`, `= 0`, `2 ≤` are comparisons with numerals. The supremum is over a small
  family, so it is not a junk supremum.
- `IsDStable`, `Moving`, `ConstMod` are made for every ideal and contain no division, inverse or derivative other
  than the frozen `D k`. The subtraction in `ConstMod` is in the ring.
- `I.IsPrime` is Mathlib's: I ≠ ⊤ and ab ∈ I ⇒ a ∈ I or b ∈ I. So S is nonempty.
- `coord .t` is the class of the first variable, the `t` of `rows/field.txt` (`TStarChart`, `TStarSystem`, frozen).

## 4. Witnesses

(T) and (P4) are statements of non-existence: their hypotheses cannot all hold. Within δ h_F ≠ 0, (T\*_4) itself
makes "contains J" and "moving" incompatible for a prime. So the witnesses show that the rest can hold together.

- **`QS.TParts_witness_stationary`, proved** (`QS/Proofs/TParts_witness_stationary.lean`): at X91's constants
  `stationary` (δ = h_F = −4) the kernel of the evaluation at X91's point (1, 1, −1, 2, 0, 0, 0) is prime, contains
  `J k`, is D-stable, has t constant, is not moving and has `trdegMod = 0`. All hypotheses of `TConstCurv` hold
  together; the common hypotheses of the three parts hold within the guard.
- **`QS.TParts_witness_moving`, proved** (`QS/Proofs/TParts_witness_moving.lean`): at X91's constants `moving` the
  zero ideal is prime, D-stable, moving, has `2 ≤ trdegMod`, and t is not constant modulo it. Every hypothesis of
  `TCore` but the rows holds with its conclusion false; the conclusions of `TCurve` and `TConstCurv` are not
  automatic for a D-stable prime. It needs that the chart ring is a domain in which the coordinates are
  algebraically independent: `QS.TStar.isDomain_chartRing`, `QS.TStar.algebraicIndependent_coord`
  (`QS/Proofs/TStarChartDomain.lean`, proved: the chart ring embeds into the field of rational functions).

Lemmas on the definitions, all proved (`QS/Proofs/TStarPrimes.lean`): `D_mem_of_coord`, `moving_iff`,
`isDStable_J`, `J_le_iff_rows`, `trdegMod_eq_trdeg_quotient`, `constMod_of_trdegMod_eq_zero` (a prime of
transcendence degree 0 is a point: every f is constant modulo it), `not_moving_of_constMod`.

**Not stated, and why:**

- *"Moving" cannot be dropped* (a set of zeros of D of dimension ≥ 1 or ≥ 2 inside the rows at fixed constants in
  the guard). The brief says such curves and surfaces exist. I found no source: M142 REVIEW, Link 6, says "if
  present", and graph fact 29f45d4d treats "a curve of stationary states" as a possibility to exclude. A count
  (heuristic) does not decide it: the stationary points of the rows form a 10-dimensional family in the
  21-dimensional space of points and constants (M163 §3.7, Remarks (a): "the whole Killing family (dimension 10)"),
  so at fixed constants one expects isolated points, and a curve only at special constants. "Moving" is a hypothesis
  of the sources either way, so the statements do not depend on this; but the brief's sentence "without it the
  statements are false" is unverified.
- *A moving D-stable prime of transcendence degree 1* (hypotheses 2-4 of `TCurve` without the rows): it would be an
  explicit algebraic orbit of D. None is recorded.
- *The guards are needed.* At h_F = 0, (T\*) is open (§5); nothing is known at δ = 0.
- A proof inside Lean of a witness on a positive-dimensional subset of the zero set of the rows would need the rows
  as polynomial identities on a parametrized family, which is the certificate lanes' machinery, not a small proof.

## 5. The fit test: the composition is proved

`swarm/M170/fit/TStar4OfParts.lean` proves `QS.TStar4OfParts` from the statements as they stand
(`theorem QS.Fit.ofParts`; run and output in `swarm/M170/fit/check.txt`: axioms `propext`, `Classical.choice`,
`Quot.sound`). It is not under `QS/`: `rules/lean/STATEMENT_LANE.md` leaves `X.proof := sorry` in a statement lane,
and the plan gives this proof to K1. Moving the file's content into `QS/Proofs/TStar4OfParts.lean` closes
`TStar4OfParts` (about 100 lines; the orchestrator's call).

What the proof shows about the fit:
- the guards compose: δ h_F ≠ 0 gives δ ≠ 0 for `TConstCurv`;
- transcendence degree 0 needs no hypothesis: `constMod_of_trdegMod_eq_zero`, then `TConstCurv`;
- M163's Lemma 1(a), (b) holds for a minimal prime without Noetherianity: for f in a minimal prime P of J there are
  s ∉ P and n with s fⁿ ∈ J (localization at P); differentiating a f^(m+1) ∈ J and multiplying by a gives
  (m+1)(a² Df) f^m ∈ J; after n steps s^i (Df)^j ∈ J ⊆ P, so Df ∈ P. Characteristic 0 enters in the division by m+1.

## 6. For the next lanes

- **K1:** §5. The lemmas it needs are public in `QS/Proofs/TStarPrimes.lean`; the rest is in the fit file.
- **K2-K5** (proofs of the parts): the hypotheses arrive as `I.IsPrime`, `J k ≤ I`, `IsDStable k I`, `Moving k I`,
  and `trdegMod I` on `FractionRing (ChartRing ⧸ I)`, which is the field they work in. `moving_iff` and
  `J_le_iff_rows` convert to the other forms. The eight rows are in I only through Theorem A (C2's lane).
- **Places (#9), gradings (#10):** `isDomain_chartRing` is a theorem, not an instance (instances live in `QS/Defs/`
  only). If a later definition needs `IsDomain ChartRing` as an instance, its owner adds it in its own Defs file from
  this theorem.

## 7. Checks

- `lean/check.sh`: PASS (`swarm/M170/check.txt`). `sorry`: `QS.TCore.proof`, `QS.TCurve.proof`,
  `QS.TConstCurv.proof`, `QS.TStar4OfParts.proof` (and the frozen `QS.N.proof`, `QS.TStar4.proof`).
- Internally checked only; the careful review is the referee's. English texts were written before the Lean.
- Each statement reread with the source hidden and the definitions unfolded (§2, §3).
