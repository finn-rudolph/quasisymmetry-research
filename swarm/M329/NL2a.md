# NL2a · 25E, 25C, 26′ (and a small 25F) in Lean's terms

M329, 21 Dec. For X325 (statement lane S2) and the assembly A. The statements import Defs only: the frozen
`PressureClock`, `PressureRows`, `PressureArc`, `PressureGerms`, and X325's draft `PressureConic` (D1
`HasConicTypeOn`, D2 `HasLowerWaveOn`, as in [x325/](x325/) at 29e70de). The names are proposals.

**Evidence.** The design and the Lean sketches are mine (heuristic, unbuilt). The mathematics is X313's, ACCEPTED in
[X313 REVIEW](../X313/REVIEW.md) (25E, 25C, 26C, 26′, including the frequency test). Line numbers are verified by
reading the sources at `e17a7a9`.

## 0. Summary and two departures from the plan

| # | Name | Form | Returns |
|---|---|---|---|
| 25E | `EarlyPairConic` | one Taylor center s | (1,1) and (3,3) inactive at s, `taylorAt pD s = 0`, `taylorAt Yc s = 0` |
| 25C | `CubicPairConic` | **on 20's analytic subarc** | type a ∈ {2, 4/3} conic on that arc, its nonzero lower wave |
| 26′ | `CubicFirstConic` | smooth interval J | an open type-2 subarc with Dk ≠ 0 and a nonzero (3,1) wave; (3,3) absent on J |
| 25F | `ConicCubicFrequency` | interval with a conic | cubic pairs whose frequency does not fit the type vanish |

**Departure 1: 25C is stated on 20's subarc, not at one Taylor center.** My reasons:
1. Its only consumer, 26′, needs interval predicates. 26C (`ThirdSpeedExclusion`) and 23H take `HasConicTypeOn` and
   `HasLowerWaveOn` on an open set. With the Taylor form, the passage from series at s to functions on the arc
   would sit in 26′. Here it sits once, inside 25C's proof. It is the existing identity theorem
   `eqOn_zero_of_taylorSeries_eq_zero` (`QS/Lib/TaylorFieldAnalytic.lean:61`), applied on 20's analytic arc.
2. X158 L, the fallback for 25C (route.md, "Standalone L"), proves exactly this form. If C2's curve route at P5
   stalls, L replaces the proof, and 26′, A and the statement stay unchanged.
3. The frequency test then runs on an interval where the conic is known as functions. There it is a translation by
   π/|ω|: generic, frame-free and independent of `Curve`. In the Taylor form it would have to run at one center:
   a differential automorphism of ℂ(q, k) with q = e^{inl/2}, built inside the `Curve` world. No consumer needs
   that extra strength. REVIEW's single-center convergence argument stays valid, but unused.

**Departure 2: 25E does not return absence of the low cubic (3,1), and a fourth statement 25F does the frequency
test on intervals.**
- At a bounded end with ρ = 1, the P5 end analysis gives (1,1) = 0 (`FullEnd.first_missing`, line 44) and (3,3) = 0
  (`FullEnd.third_missing`, line 64). (3,1) passes the growth bound m/ρ ≤ 4. Only the translation test removes it
  (X313 route, "Bounded spin with early activity", last two sentences; "The cubic choice", step 3).
- At one Taylor center the curve sees smooth data only, so that test would again need the single-center algebraic
  version. Under X313's 25E it is needed exactly once, for ρ = 1 and (3,1) in 25E. I move it to E, which works on
  the whole interval, where the type-1 conic is known as functions.
- 25E then returns only what the curve proves. 25C's proof and E share one interval lemma, 25F. X158 L shares it
  too ("the translation filter").
- I propose 25F as a **statement**, so that A (E) and C2 (25C) can take it as an argument (`of_companions`) and a
  small lane can prove it early, off the critical path. If the orchestrator prefers no fifth statement, 25F becomes
  a Lib lemma in a module that does not import `Curve`, and E waits for it.
- If X325 or the referee prefer X313's 25E verbatim, add `¬d.modes.ActiveAt s 3 1` to 25E's conclusion. E then
  needs no 25F, but C1 must prove the single-center test (estimate in NL2b §4).

## 1. Common conventions

- `d : PressureData`; `J s` as in frozen 25. `TaylorRowsThrough d s 3` is P5 at s (Riccati, then `Q d m`, `C d m i`
  for m ≤ 4). `ActiveThroughAt s r` means ∃ j ≤ r, slot, positive squared amplitude at s.
- Activity is constant on a preconnected J, by the oscillator laws in `RegularOn.modes`. The pair version of
  `PressureData.particularThrough_of_inactive` (`QS/Proofs/CubicFirstExclusionArc.lean:45`) gives it. Hence
  "inactive at one s ∈ J" equals `AbsentOn J`, and `¬ParticularThrough J 3` equals "a cubic is active at every s".
- `HasLowerWaveOn J a A ω U V` includes the absence of every other pair through degree three. D2 needs no change.

## 2. 25E · `EarlyPairConic`

~~~lean
def EarlyPairConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.CompatibleOn J →
    ∀ s ∈ J, TaylorRowsThrough d s 3 → d.ActiveThroughAt s 2 →
      IsAlgebraic (d.clockField s) (taylorAt d.k s) →
        ¬d.modes.ActiveAt s 1 1 ∧ ¬d.modes.ActiveAt s 3 3 ∧
          taylorAt d.pD s = 0 ∧ taylorAt d.Yc s = 0
~~~

- **Hypotheses.** Those of frozen 25 (`ClockCurveExclusion`), with three changes: rows through 3 instead of 4;
  activity of (1,1) or (2,2) (that is `ActiveThroughAt s 2`) instead of through 4; and the algebraicity of k over
  ℂ(u) is a hypothesis, not the negated conclusion. Quartic pairs are free, as is the pressure slope.
- **Returns,** about the same `d, s`:
  - (1,1) and (3,3) inactive at s;
  - `p_d = Y = 0` as full series at s. `taylorAt d.pD s = 0` is literally the curve's `u.p = 0`, and
    `taylorAt d.Yc s = 0` is `u.Y = 0` (`Curve.p`, `Curve.Y` are these series by definition).
  - (2,2) active at s follows from the hypothesis and the first conjunct. Add `d.modes.ActiveAt s 2 2` only if the
    referee wants X313's wording; it costs one line.
- **Proof route (C1).** Build `Curve3` from 24 at r = 3, with the link `u.d = d ∧ u.s = s` (brief probe). Then:
  - the P5 classification (NL2b §2) leaves only the ρ = 1 alternative. Half, the 3/4 alternative and Slow all
    exclude early pairs, and `Full.exclude` contradicts a divergent end;
  - `small_regular` and `bounded_conic` give `Conic u 0`. Its `speed` and `tilt` fields with b = 0 give `u.p = 0`
    and `u.Y = 0`;
  - the ρ = 1 alternative carries ¬(1,1) and ¬(3,3).
- **Consumer: E (inside 29′; assembly A).** On nonempty preconnected J with `RegularOn`, `CompatibleOn`, `P5 d J`
  and Π, with an early pair active somewhere:
  1. it is active at every s. P5 gives `TaylorRowsThrough d s 3` and `taylorAt (C d 4 3) s = 0` (new two-line
     `P5.taylorRowsThrough`, a copy of `P6.taylorRowsThrough`, `QS/Proofs/CubicFirstExclusionTaylor.lean:23`);
  2. 28 gives `IsAlgebraic (d.clockField s) (taylorAt d.k s)` at every s, and 25E applies at every s;
  3. coefficient 0 (`taylor_coeff_zero`) gives `pD = Yc = 0` on J. The activity facts give (1,1) and (3,3) absent
     on J;
  4. the ODE glue (Riccati; 22's conic lemmas, `QS/Lib/ParticularConicExtend`, as the plan says) gives
     `HasConicTypeOn J 1 A n l₀`;
  5. on a type-1 conic, z₂₂/Z has derivative zero (DZ = 2inZ, Z ≠ 0), so (2,2) is a wave (U, V);
  6. 25F with a = 1 gives (3,1) absent on J, hence `HasLowerWaveOn J 1 A n U V`;
  7. then 23F applies (hypotheses as X325 will state them after NL1a: type 1, wave, P5, `CompatibleOn`) and
     contradicts Π.
- **Witnesses.**
  - Frozen 25's witness ([page](../../lean-pressure/statements/ClockCurveExclusion.md), X164 zero slope) meets every
    hypothesis at every center: P5 on ℝ, (2,2) active, k algebraic over ℂ(u), both quartics active.
  - Its conclusion holds there and is not empty: σ = Dk/(nk), τ = I₂ − n/K give `p_d = Y = 0`, and
    (a₂₂, b₂₂) = n(1 − 2AI₂²)(Kσ, K − A)/4 is D2's type-1 wave with U = 0, V = n(1 − 2AI₂²)/4.
  - It shows that the (2,2) wave and the quartics must stay allowed.
  - 24's P4 turn control (Gc = 0, Dk(0) = 0) shows that activity at a turn is meant. It is P4 only, so it is not a
    25E witness.

## 3. 25C · `CubicPairConic` (on 20's subarc)

~~~lean
def CubicPairConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → d.AnalyticOn J → (∀ l ∈ J, deriv d.k l ≠ 0) →
    ((∀ l ∈ J, 0 < d.Gc l) ∨ (∀ l ∈ J, d.Gc l = 0)) → (∀ s ∈ J, d.LowerAlgebraicAt s) →
    d.ParticularThrough J 2 → Pressure.P5 d J → ¬d.ParticularThrough J 3 →
      ∃ a A ω l₀ U V : ℝ, (a = 2 ∨ a = 4 / 3) ∧ d.HasConicTypeOn J a A ω l₀ ∧
        d.HasLowerWaveOn J a A ω U V ∧ 0 < U ^ 2 + V ^ 2
~~~

- **Hypotheses.** Here J is the subarc. The four hypotheses after `AnalyticOn` are 20's subarc output, verbatim
  (`ParticularAlgebraicity`, second conjunct). Keep all of them, including the Gc dichotomy and Dk ≠ 0, which
  the curve route does not use: the L fallback may need them, and 26′ has them for free. No pressure, j₄ or
  quartic restriction.
- **Returns,** about the same `d, J`, one of two exclusive alternatives:
  - a = 2: n = 2ω, `K = A + √(A²−1) cos(2ω(l − l₀))`, `σ = (Dk/k)/ω`, `τ = I₂ − Aω − ω/K` on J, A > 1,
    z₃₁ = (U + iV)Z with U² + V² > 0, and (1,1), (2,2), (3,3) absent on J;
  - a = 4/3: n = 4ω/3, the same K and σ, `τ = I₂ − Aω/3 − ω/K`, z₃₃ = (U + iV)Z², and (1,1), (2,2), (3,1) absent
    on J.

  These are equalities of functions on J, about the input `d`. Nothing is packed in a `Nonempty`.
- **Proof route (C2).**
  1. Pick s ∈ J. `curvature_algebraic` (`CubicFirstExclusionTaylor.lean`, retyped to r = 3; it already calls
     `clock_of_state` with an r-bound) turns `LowerAlgebraicAt s` into k algebraic over ℂ(u) at s.
  2. `Curve3` at s. The P5 classification leaves the bounded types ρ = 1/2, 1, 3/4. Full and Slow are excluded as
     in 25E, Slow because a cubic is active.
  3. `Conic u (1 − ρ)` at s. Its four fields are series identities at s for K, σ, τ (with A = `meanAt` > 1).
     Choose l₀ from K(s), DK(s), then extend each identity to J with the identity theorem on `d.AnalyticOn J`.
     This gives `HasConicTypeOn J (1/ρ) A (ρn) l₀`.
  4. 25F on J: at a = 1 both cubics vanish, a contradiction; at a = 4/3, (3,1) vanishes. At a = 2, (3,3) is
     already inactive at s (`half_absent`, `ClockEndBalanceStationaryEnd.lean:144`, gives `NoEarly`), hence absent
     on J.
  5. The surviving pair over Z or Z² has derivative zero, so it is a wave. Activity gives U² + V² > 0.
- **The 4/3 branch → 26C.** With a = 4/3 the output is `HasConicTypeOn J (4/3) A ω l₀`,
  `HasLowerWaveOn J (4/3) A ω U V` and `0 < U² + V²`. These are 26C's three hypotheses with the same J.
  26C's other hypotheses: `J.Nonempty`, `IsPreconnected J` and `d.RegularOn J` are 25C's own, and j₂ = 0 comes
  from `CompatibleOn` and the active (3,3) (`ActiveClock.active_support`, `QS/Lib/ActiveClockFieldActivity.lean`,
  first conjunct). 26C then gives `¬P5 d J`, against 25C's hypothesis. So 26′ rules this branch out. 25C itself
  does not call 26C, which keeps C2 independent of T1.
- **Witnesses.**
  - a = 2: frozen 26's witness 2 (X158 S): analytic P5 on ℝ, gn = 1, pp > 0, degrees one and two particular, only
    (3,1) active among the cubics. Take J an open arc between two turns, so that Dk ≠ 0. Lower algebraicity holds
    on a conic: K = k², Dk/k = ωσ, and (DK)² is a polynomial in K. The conclusion holds with a = 2.
  - a = 4/3: X325's third witness (`statements/ThirdSpeedExclusion.md`, Witnesses) has every hypothesis but the
    level-four rows C₄₂, C₄₃, Q₄. By 26C the 4/3 branch never occurs, and it is stated only to decouple the lanes.

## 4. 26′ · `CubicFirstConic`

~~~lean
def CubicFirstConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → d.ParticularThrough J 2 → Pressure.P5 d J → ¬d.ParticularThrough J 3 →
      d.modes.AbsentOn J 3 3 ∧
        ∃ I ⊆ J, I.Nonempty ∧ IsOpen I ∧ IsPreconnected I ∧ (∀ l ∈ I, deriv d.k l ≠ 0) ∧
          ∃ A ω l₀ U V : ℝ, d.HasConicTypeOn I 2 A ω l₀ ∧ d.HasLowerWaveOn I 2 A ω U V ∧
            0 < U ^ 2 + V ^ 2
~~~

- **Hypotheses.** Those of frozen 26 (`CubicFirstExclusion`), with P5 in place of P6 and the negation of its
  conclusion as a hypothesis.
- **Returns,** about the same `d, J`: (3,3) absent on all of J (X313's last sentence of 26′), and an open
  preconnected subarc I with Dk ≠ 0 on which d is a type-2 conic (n = 2ω) with z₃₁ = (U + iV)Z ≠ 0.
  - `MovesOn J` (X313: "k moves") follows from Dk ≠ 0 on the nonempty open I, and I omit it.
  - `HasConicOn I 2 …` (22's predicate) follows from `hasConicOn_iff` (X325's `QS/Lib/ConicType.lean`) if 23H is
    stated with it.
- **Proof route (C2), all on J.**
  1. A cubic is active at every s.
  2. If not `MovesOn J`: 24 at r = 3 at any s (rows from `P5.taylorRowsThrough`, activity through 3) gives a
     nonconstant curvature series, against constant k on an open set. The frozen statement of 24 already allows
     r = 3. X158 T is not needed.
  3. If `MovesOn J`: `P5.cubic_trig` (`CubicFirstExclusionArc.lean`, already at P5) and 20 give the subarc I and
     20's four facts.
  4. Restrict `RegularOn`, `CompatibleOn`, `ParticularThrough J 2` and `P5` to I (four small mono lemmas, NL2b
     §3). Apply 25C on I.
  5. The 4/3 branch contradicts 26C, as in §3. In the 2 branch, (3,3) absent on I gives (3,3) absent on J.
- **Consumer: 23H (inside 29′).**
  - 29′'s cubic branch has E, so `ParticularThrough J 2`, and `¬ParticularThrough J 3`. It calls 26′.
  - It restricts `RegularOn`, `CompatibleOn` and `P5` to I and calls 23H with `HasConicTypeOn I 2 A ω l₀`,
    `HasLowerWaveOn I 2 A ω U V` and the activity. 23H contradicts Π.
  - X325 should state 23H on an arbitrary nonempty open (preconnected) set I with `RegularOn I`, `CompatibleOn I`
    and `P5 d I`, not on the whole J, so that this call needs no extension.
- **Witnesses.**
  - Frozen 26's witness 2 on J = ℝ meets every hypothesis; the conclusion holds, with I an arc between turns.
  - Witness 3 of frozen 26 (P4 only) shows that P5 is needed: both cubics active, no type-2 restriction.
  - Witness 1 (X87 helix) is particular. It lies outside the hypotheses and tests nothing here.

## 5. 25F · `ConicCubicFrequency` (proposed)

~~~lean
def ConicCubicFrequency : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    ∀ a A ω l₀ : ℝ, d.HasConicTypeOn J a A ω l₀ →
      d.modes.AbsentOn J 1 1 → (a ≠ 1 → d.modes.AbsentOn J 2 2) →
      (∀ l ∈ J, Pressure.C d 4 3 l = 0) →
        (a ≠ 2 → d.modes.AbsentOn J 3 1) ∧ (a = 1 → d.modes.AbsentOn J 3 3)
~~~

- **Content.** X313 route, "The cubic choice", step 3, which REVIEW accepts: a surviving cubic index satisfies
  m/(2ρ) = am/2 ∈ ℤ. At a = 1 neither index survives, at a = 4/3 only 3, at a = 2 both.
  - The growth bound, which removes (3,3) at a = 2, belongs to the end analysis, not here. So at a = 2 the
    statement claims nothing.
  - On a type-1 conic, (2,2) is automatically a Z-wave, so it needs no hypothesis. At a = 4/3 an active (2,2)
    would break the period (e^{8πi/3} ≠ 1), hence `a ≠ 1 → (2,2) absent`.
  - Only C₄₃ of P5 is used. No selection rule, j₂, quartic or pressure restriction.
- **Proof sketch (frame-free).**
  1. `HasIncrementsOn` (19's proof, valid for regular data) gives a₃₁ − 3a₃₃ = 5·C(d.without 3) 4 3 on J.
  2. Extend the lower data by D1's formulas, and the pairs by their phases (`OscillatesOn.phases`), to a model d̃
     that is regular on ℝ and equals d on the open J. Rows are local, so the identity holds for d̃ on J.
  3. C(d̃.without 3) 4 3 is analytic on ℝ, so the identity holds on ℝ (identity theorem).
  4. C(d̃.without 3) 4 3 is invariant under l ↦ l + π/|ω|: the lower data of d̃ are, and the rows commute with
     translations. The pair z₃ₘ gains the factor e^{±iπam}.
  5. Independence of cos and sin at the frequencies n and 3n finishes the proof.

  Sizes in NL2b §4.
- **Consumers.** E (step 6, a = 1), 25C's proof (step 4, a ∈ {1, 4/3}), and X158 L if it is ever used.
- **Witnesses.**
  - Frozen 25's witness: a = 1 with active (2,2), and the conclusion holds.
  - Frozen 26's witness 2: a = 2 with active (3,1), which shows that a = 2 must be exempt for (3,1).

## 6. New definitions; frozen statements

- **No new definition** is needed beyond D1 and D2. Optionally, X325 may factor D2's local `wave` into a public
  definition (pair (j, m) equals (U + iV)·(x + iy) on J), so that E and 25C's proof can name it. Statements do not
  need it.
- **No frozen statement looks wrong.**
  - 24 allows r = 3 with exactly the clauses needed: nonflat k, the `FiniteClockStateAt s 3` exchange, and the
    jet-field bound through three without early pairs.
  - 20's subarc clause gives every hypothesis of 25C.
  - 28's hypotheses are available from P5 at every center.
- **Two remarks for X325's drafts.**
  - (a) `HasLowerWaveOn` puts no condition on (2,2) for a = 4/3 beyond absence. Good: 25F needs exactly that.
  - (b) 23H and 23F should be stated on an arbitrary nonempty open preconnected set with its own `RegularOn`,
    `CompatibleOn` and `P5`, since E applies 23F on J and 29′ applies 23H on 26′'s subarc I.

## 7. How the pieces meet (one diagram)

~~~text
P5 on J, Π, CompatibleOn
 ├ early active ─ each s: 28 → dependent → 25E: ¬11, ¬33, pD = Yc = 0 (series at s)
 │               → on J: ODE glue → type 1; (2,2) wave; 25F(a=1) → ¬31 → 23F → ¬Π
 └ E holds, cubic active ─ 26′: [24(r=3) | 20 → subarc I → 25C → a=4/3 → 26C → ✗ | a=2]
                           → type 2 on I, z₃₁ wave ≠ 0 → 23H → ¬Π
~~~

## 8. Lean check

**Update 07:25.** X325's [result.md](x325/swarm/X325/result.md) (10d83f5), "Lean checks", reports: "M329's NL2a
statement probe elaborates". X325 also ran its own use checks of 25C's 4/3 branch with 26C, of coefficient zero in
25E, and of the type-1 use of 25F. This is X325's check (internally checked there), not mine.

X325's statement files at 10d83f5 match §§2–5 here word for word: 26′ names the subarc `S`, not `I`, and the
`QS.PressureData.` dot forms are the same. D1, D2 and 26C are identical to the copies in the probe. 23F and 23H are
stated on any nonempty, preconnected, regular J, as remark (b) of §6 asked. They take 22's `HasConicOn`, which X325's
proved `hasConicOn_iff` links to D1.

The drafts above, with copies of D1, D2 and 26C and two composition `example`s (25C's 4/3 branch into 26C; 25E's
series into a value), are in [probe/NL2aStatements.lean](probe/NL2aStatements.lean). **I could not typecheck it
here:** this lane's sandbox hides `~/.elan`, so `lake` is not found. Command for anyone with the toolchain, from
`lean-pressure/`: `swarm/sw lean-pressure M329 lake env lean ../swarm/M329/probe/NL2aStatements.lean`. It imports
only `QS.Defs.PressureClock` and `QS.Defs.PressureArc`.
