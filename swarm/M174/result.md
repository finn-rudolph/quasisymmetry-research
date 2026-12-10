# M174 result: places and the curve leaves (track K2), statements

Lane M174 (Claude Fable 5.2), 9 Dec 2026, 17:20 to 18:17, worktree `~/Code/mhd_wt/M174`, branch `M174`, cores 8-11.

**Summary.** One definition file, `QS/Defs/Places.lean`, and 21 statements: the place lemma in ten statements
and three witnesses (careful, one English text), the pole cells of [58f63063] in M158's fan form, three leaves of
[c398917b], two leaves of [90f798f4], and the two compositions to the frozen `QS.TCurve` and `QS.TConstCurv`
(light). Every proof in `QS/Proofs/` is `sorry`, as the brief asks; no statement was proved anywhere. The witnesses
are stated and **not proved** (§4 says why they are not small). `lean/check.sh` passes (`swarm/M174/check.txt`).
**Memory: 2 GB was enough for every check** (a statement file builds in 1 to 3 s after the frozen files are
replayed from the copied build; the whole check takes about one minute).

## 1. The statements

All files are under `lean/`. Review tier: the place lemma and its witnesses careful, the rest light (the brief).

| Lean name | file | source | proof |
|---|---|---|---|
| `QS.PlaceInduced` | `QS/Statements/PlaceInduced.lean` | [b3997828], `swarm/M152/lemma.md` §0, "D extends uniquely to F′" | `sorry` |
| `QS.PlaceShift` | `QS/Statements/PlaceShift.lean` | §0: "every derivation has some shift", Lemma 0 (d), the sentence "every place is one of: transversal, tangent" | `sorry` |
| `QS.PlaceGraded` | `QS/Statements/PlaceGraded.lean` | Lemma 0 (a), (b), (c), (e) | `sorry` |
| `QS.PlaceRamified` | `QS/Statements/PlaceRamified.lean` | clause E (§1) | `sorry` |
| `QS.PlaceStatic` | `QS/Statements/PlaceStatic.lean` | clause S (§2) | `sorry` |
| `QS.PlaceLeading` | `QS/Statements/PlaceLeading.lean` | clause G (§3) | `sorry` |
| `QS.PlaceCurve` | `QS/Statements/PlaceCurve.lean` | clause C (§4), first sentence | `sorry` |
| `QS.PlaceRegular` | `QS/Statements/PlaceRegular.lean` | clause R (§5), parts (i) to (iii) | `sorry` |
| `QS.PlaceTaylor` | `QS/Statements/PlaceTaylor.lean` | clause F (§6), on the valuation ring | `sorry` |
| `QS.PlaceTwisted` | `QS/Statements/PlaceTwisted.lean` | `swarm/M155/lemma_addendum.md`, clause T, part (i) | `sorry` |
| `QS.PlaceLemma_witness` | `QS/Statements/PlaceLemma_witness.lean` | witness: `statements/PlaceLemma.md`, Witnesses | `sorry` |
| `QS.PlaceLemma_witness_transversal` | `QS/Statements/PlaceLemma_witness_transversal.lean` | witness | `sorry` |
| `QS.PlaceLemma_witness_regular` | `QS/Statements/PlaceLemma_witness_regular.lean` | witness | `sorry` |
| `QS.CurvePoleCells` | `QS/Statements/CurvePoleCells.lean` | [58f63063], third evidence entry (M158's case split); `swarm/M158/result.md` §0 item 2, §2 | `sorry` |
| `QS.CurveNoPoleI` | `QS/Statements/CurveNoPoleI.lean` | [c398917b] alt. 1 at h_F ≠ 0: `swarm/X75/alt1.md`; `swarm/M155/cert/alt1_*.json` (10 files) | `sorry` |
| `QS.CurveNoPoleII` | `QS/Statements/CurveNoPoleII.lean` | [c398917b] alt. 2: `swarm/X75/arclength.md`, `alt2.md`; `swarm/M152/cert/curve_ii_full.json` | `sorry` |
| `QS.CurveNoPoleIII` | `QS/Statements/CurveNoPoleIII.lean` | [c398917b] alt. 3: `swarm/X75/alt3.md`; `swarm/M155/cert/alt3_first_exponent.json`, `alt3_finite.json` | `sorry` |
| `QS.TCurveOfLeaves` | `QS/Statements/TCurveOfLeaves.lean` | `swarm/X75/result.md`, second paragraph; NPN §5 (P4) | `sorry` |
| `QS.ConstCurvAlgebraic` | `QS/Statements/ConstCurvAlgebraic.lean` | [90f798f4]: `swarm/X73/constant_curvature.md`, "Algebraicity follows at level four" | `sorry` |
| `QS.ConstCurvNoPole` | `QS/Statements/ConstCurvNoPole.lean` | the same file, "The pole is impossible" | `sorry` |
| `QS.TConstCurvOfLeaves` | `QS/Statements/TConstCurvOfLeaves.lean` | the same file (the proof of its Theorem); NPN §5 (P5) | `sorry` |

(NPN = `statements/N_proof_nodes.md`.) English text of the careful statements: `lean/statements/PlaceLemma.md`
(Statements 0, 1, 1b, 2, 3, 3b, 4, 5, 6, 7 and the witnesses). It is one file for the ten statements of the one
graph fact, as M169 did for `CertSound.md`; the rule asks for one file per statement, so this is a choice to
confirm.

Register: 22 rows `draft M174` in `lean/STATEMENTS.md` (one for `QS/Defs/Places.lean`, 21 for the statements).
Lemmas on the definitions, proved, in `QS/Proofs/Places.lean` (§6).

The statements in short. `val f` is `ν (toFF I f)`, the valuation of the class of the chart-ring element `f`.

    setting P (place lemma):  ∀ k, ∀ I prime, IsDStable k I, ∀ F' a field, finite over FunctionField I (ℂ-tower),
                              ∀ δ : Derivation ℂ F' F', IsInduced k I δ, ∀ ν, IsPlace ν → …
    PlaceInduced   ∃! δ, IsInduced k I δ
    PlaceShift     (∃ s, HasShift ν δ s) ∧ (δ ≠ 0 → ∃ s, IsExactShift ν δ s ∧ (IsTransversal ν δ s ∨ ∃ g, ν g = 0 ∧ ν (δ g) = s))
                   ∧ (IsDRegular ν δ ↔ HasShift ν δ 0)
    PlaceGraded    ∀ s z, ν z = 1 → (HasShift ν δ s → ∃ dbar φ, IsGraded ν δ s z dbar φ)
                   ∧ (IsTransversal ν δ s ↔ HasShift ν δ s ∧ ∃ dbar φ, IsGraded … ∧ dbar = 0 ∧ φ ≠ 0)
                   ∧ (∀ D', δ = z^s D' → IsDRegular ν D' → (∃ g ∈ O, ν (D' g) = 0) →
                        HasShift ν δ s ∧ ∀ dbar φ, IsGraded … → dbar ≠ 0 ∧ dbar (res g) = res (D' g))
    PlaceRamified  ν place of F, ν' place of F', LiesOver ν' ν e: shift ≥ s ⇒ shift ≥ e·s; exact ⇒ exact;
                   transversal s ⇒ transversal e·s; D-regular ⇒ D-regular
    PlaceStatic    ν(y i) ≥ −w i, η i ≡ z^(w i) y i mod m, P over K₀ of weight ≤ N: z^N P(y) ∈ O, ≡ P_N(η) mod m
    PlaceLeading   with (dbar, φ) graded at (ν, s, z), D(y i) = Φ i(y), wt Φ i ≤ w i + σ: the three cases of G,
                   and (D_top^j G_N)(η) = 0 for G(y) = 0
    PlaceCurve     + Moving, trdegMod I = 1, ν p = 1: ∃ φ : F' →+* LaurentSeries ℂ injective, ℂ ↦ constants, p ↦ X,
                   order = ν, dense image, φ(δ f) = φ(δ p)·d/dX φ(f);  and ∃ s, IsTransversal ν δ s
    PlaceRegular   D-regular ν, τ ≠ 0, ν τ > 0: (i) δ{ν ≥ n} ⊆ {ν ≥ n}, δ(τ^n O) ⊆ τ^n O; (ii) ev ∘ ∂ = δ ∘ ev,
                   ev(A) ⊆ O; (iii) ev(Q + T P') = 0 ⇒ ν(ev Q) > 0
    PlaceTaylor    D-regular ν: ∃ T : O →+* O[[v]] injective, j!·coeff_j(T f) = δ^j f, T(δ f) = d/dv T(f)
    PlaceTwisted   ∀ k, (∀ j, c·r_j = c_[j] ∧ d·s_j = d_[j]) ∧ 2η = r_2 − s_2          (in the chart ring)

    setting L (leaves):  ∀ k, guard, ∀ I prime, J k ≤ I, IsDStable k I, Moving k I, trdegMod I = 1,
                         ∀ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν → …
    CurvePoleCells (guard δ h_F ≠ 0)  val t > 0 → cell (i) ∨ wall ∨ cell (ii) ∨ cell (iii)       (§2, reading 6)
    CurveNoPoleI   (δ h_F ≠ 0)  val t > 0 → val x ≥ 0 →
                   ((ℓ − x → 0 ∨ ℓ − 2x → 0) ∧ val (c − d) ≥ 0) ∨ ((ℓ − 2x → 0 ∨ 3ℓ − 4x → 0) ∧ 2 val (c − d) + val t = 0) → False
    CurveNoPoleII  (δ h_F ≠ 0)  val t > 0 → val x ≥ 0 → val (c − d) ≥ 0 → val (t ℓ² + 1) > 0 → False
    CurveNoPoleIII (δ h_F ≠ 0)  val t > 0 → 2 val x + val t = 0 → 2 val ℓ + val t ≥ 0 → 2 val (c − d) + val t ≥ 0 → False
    ConstCurvAlgebraic (δ ≠ 0; no trdeg hypothesis, no place)  ConstMod I t → trdegMod I ≤ 1
    ConstCurvNoPole    (δ ≠ 0)  ConstMod I t → ¬ ν (toFF I x) < 0
    TCurveOfLeaves      :=  CurvePoleCells → CurveNoPoleI → CurveNoPoleII → CurveNoPoleIII → TCurve
    TConstCurvOfLeaves  :=  ConstCurvAlgebraic → ConstCurvNoPole → TConstCurv

("f → 0" abbreviates `0 < val f`.)

## 2. Readings, and which of them change what a theorem says

**Change what the theorem says:**

1. **The place lemma without the rows.** The source's setting has R_0, …, R_7 ∈ I(S). The ten statements of the
   place lemma assume only that `I` is prime and `D`-stable. They are stronger than the source as written and equal
   to what its proofs prove (no step uses the rows). With the rows, no witness could exist at δ h_F ≠ 0 with D ≠ 0,
   since (T\*) says there is no such S. Said in `PlaceLemma.md`.
2. **Clause F on the valuation ring, not on its completion** (`PlaceTaylor`): weaker than the source. The completion
   with the extended derivation is not built (Mathlib has `AdicCompletion`, but no extension of a derivation by
   continuity). The source's proof is the binomial Leibniz rule and works for any commutative ℚ-algebra with a
   derivation, so the statement on the completion follows by the same proof once D is extended.
3. **Guards.** `CurveNoPoleII` and `CurveNoPoleIII` are stated at δ h_F ≠ 0; their sources hold at δ ≠ 0
   (`curve_ii_full.json` and the alt. 3 certificates need only δ ≠ 0). Weaker than the sources; the brief's
   decision ("guards as in the frozen statements; everything at h_F = 0 is outside the route"). `CurvePoleCells`
   and `CurveNoPoleI` are at δ h_F ≠ 0 as their sources. The two leaves of [90f798f4] are at δ ≠ 0, as `TConstCurv`.
4. **Four rows.** Every curve statement has `J k ≤ I`, the frozen four-row ideal, as `TCurve` and `TConstCurv`
   do. The sources and the certificates use the eight rows. As M170 noted for the frozen parts: a `D`-stable prime
   that contains the eight rows contains `J k`; the converse is M163's Theorem A, not yet in Lean. So until
   Theorem A is in Lean the leaves are formally stronger than what their certificates prove.
5. **The leaves are about places of F = ℂ(S) itself, with hypotheses in valuations.** The certificates work in a
   normal form on a finite extension F′ = F(p): a uniformizer p with t = p^e or t = −p²/4 exactly, Laurent series
   with integral exponents, a leading value normalized to 1 by the dilation. Each leaf states the *input* of that
   normal form in the problem's objects (which functions are bounded, which have a pole of which order, which
   combination tends to 0). So the hand steps between the two belong to the leaf's proof: the choice of the
   uniformizer (clause E, Hensel), the first-exponent step (clause P), the link from the first-exponent certificate
   to the finite one, the dilation, X75's arclength lemma for alt. 2. This is the brief's "conclusions in the
   problem's objects, never in a checker's". Exact dictionary: `CurveNoPoleI` is the `case_split` of the ten
   `alt1_*` files (x, ℓ bounded with ℓ/x → R; c − d bounded for R ∈ {1, 2}; t^{1/2}(c − d) → W ≠ 0 for
   R ∈ {4/3, 2}); the certificates' "X² = h_F ≠ 0" is not a hypothesis of the leaf, it follows from D a at order
   t⁰. `CurveNoPoleII` is the `stratum` of `curve_ii_full.json` (x and c − d bounded, t ℓ² → −1; then
   c + d = x − ℓ/2 is the certificate's V/p + x). `CurveNoPoleIII` is the `case_split` of the two `alt3_*` files
   (x = X/p with X(0) ≠ 0, ℓ = M/p, c − d = W/p, p = t^{1/2}, M(0) and W(0) free).
6. **`CurvePoleCells`: the cells, as conditions on valuations.** M158's exponents (m, d, w) are the pole orders of
   x, ℓ, z in units of ν(t)/2, and X, L, Z the leading coefficients; "L = 2X" is written `0 < val (ℓ − 2x)`,
   "Z² = 4" is `0 < val (t z² − 4)`, and so on. The cells are those of the accepted third entry of [58f63063].
   Two choices: (a) cell (ii) *includes* the m = −1 cells (x → 0, X = 2h_F L), which survive M158's fan and are emptied
   only by `curve_ii_full` (M158 REVIEW verdict 5); so the Lean conclusion is the fan's, weaker than the fact's
   list, and `CurveNoPoleII` covers them (its hypothesis is "x bounded"). (b) On the wall the cell does not assert
   X² = h_F (the fact does not list it there); the leaf does not need it.
7. **`ConstCurvAlgebraic` and `ConstCurvNoPole` are my split of X73's proof into chart statements.** The source is
   a proof in X73's own variables (section K = 1, x, u = c − d, v = Du) of the physical theorem; its two halves
   are "the orbit is algebraic" and "no place over x = ∞". In chart form: a moving invariant S ⊂ Z with t constant
   has dimension ≤ 1; such a curve has no place where x has a pole. "x moves" of the source does not appear: if t
   and x are constant on a `D`-stable prime, every coordinate is constant (§5), so `Moving` gives it.

**Do not change it:**

8. "Every derivation has some shift" is stated for the derivation D of the setting, not for every derivation of F′.
9. `IsTransversal ν δ s` is M146's condition (T) at the order k = s + 1, word for word; Lemma 0 (c) is then a
   real equivalence (in `PlaceGraded`).
10. Lemma 0 (e): "tangent to the flow" is read with M146's D′(O) ⊆ O, and "D′ inducing a nonzero map of κ" as
    D′g ∉ m for some g ∈ O.
11. Clause S and clause R (iii) state residues as congruences in F′ ("z^N P(y) − P_N(η) has positive valuation"
    with η_i ∈ F′ lifting the leading coefficients; "ev(P_m) has positive valuation"). `PlaceGraded` and
    `PlaceLeading` use the residue field itself. The two forms say the same.
12. Clause G: "for every G ∈ I(S)" is "for every polynomial G over K₀ with G(y) = 0".
13. Clause R: the element t is any nonzero τ of positive valuation with Dτ/τ ∈ O (the hypothesis
    `ν τ ≤ ν (δ τ)`, which follows from D-regularity and is kept to be literal); P ∈ A[T⁻¹] with vanishing lower
    coefficients is T^m (Q + T P′), and the factor T^m is dropped since ev(T) = τ ≠ 0.
14. Clause C: "F̂′ = ℂ((p))" is "φ is injective, preserves the order, and has dense image"; "D = V d/dp" is
    φ(δf) = φ(δp) · d/dX φ(f); "ν(V) = k + 1 for the transversal order k + 1" is `∃ s, IsTransversal ν δ s`.
15. Clause T (i) is stated in the chart ring (no prime, no place); A = (r_2 + s_2)/2 says the same as
    η = (r_2 − s_2)/2, given NPN §4's definition of A by Du = A + η − u².
16. `IsPlace` keeps "divisorial" also for curves (there it says: the residue field is algebraic over ℂ), to be the
    source's notion in every dimension.
17. Subvarieties as primes, "D ≠ 0 on S" as `Moving`, "t constant" as `ConstMod`: as in M170's frozen files.

## 3. The definitions (`QS/Defs/Places.lean`, namespace `QS.TStar`) and how the Lean represents things

    FunctionField I  := FractionRing (ChartRing ⧸ I)           toFF I : ChartRing →+* FunctionField I
    toExt I F'       := (algebraMap (FunctionField I) F').comp (toFF I)
    IsInduced k I δ  := ∀ f : ChartRing, δ (toExt I F' f) = toExt I F' (D k f)
    curv = 1/t (the frozen inverse symbol),  xMean k = a + (δ/2) t,  ell k = −D t · curv,
    sigma k = δ t + 2(c − d),  spin k = 2(c − d) + (δ/2) t                      (elements of ChartRing)
    jetR, jetS (r_0 = 1, r_{j+1} = D r_j + u r_j; the same with v),  twistC, twistD (c_[j], d_[j])
    ResidueIndep ν f := (∀ i, 0 ≤ ν (f i)) ∧ ∀ P ≠ 0 over ℂ, ν (P(f)) = 0
    ResidueTrdegEq ν r := some r elements are ResidueIndep, no r + 1 are
    IsPlace ν        := trivial on ℂ^× ∧ (∃ z, ν z = 1) ∧ ∃ r, trdeg ℂ F' = r + 1 ∧ ResidueTrdegEq ν r
    HasShift ν δ s   := ∀ f, ν f + s ≤ ν (δ f)          IsExactShift := HasShift s ∧ ¬ HasShift (s + 1)
    IsTransversal ν δ s := (∀ f, ν f ≠ 0 → ν f ≠ ⊤ → ν (δ f) = ν f + s) ∧ ∀ g, ν g = 0 → s < ν (δ g)
    IsDRegular ν δ   := (∀ f, 0 ≤ ν f → 0 ≤ ν (δ f)) ∧ ∀ f, 0 < ν f → 0 < ν (δ f)
    LiesOver ν' ν e  := 0 < e ∧ ∀ f : F, ν' (algebraMap F F' f) = e • ν f
    valRing ν, ResField ν, resMap ν   (Mathlib's valuation subring, its residue field and residue map)
    IsGraded ν δ s z dbar φ   (the graded derivation of Lemma 0 (a), (b); dbar : Derivation ℤ κ κ, φ : κ)

- **Valuations** are Mathlib's `AddValuation F' (WithTop ℤ)`: ν 0 = ⊤, ν 1 = 0, additive on products, the
  ultrametric inequality. "Discrete, normalized" is: values in ℤ ∪ {∞} and some element of value 1.
- **A definition never hides a theorem.** No definition chooses a place, a uniformizer, a residue derivation, an
  induced derivation or a completion. The statements quantify over δ with `IsInduced`, over z with `ν z = 1`, over
  (dbar, φ) with `IsGraded`; `PlaceInduced` and `PlaceGraded` say that they exist.
- **Elements of the valuation ring** enter `IsGraded`, `PlaceLeading`, `PlaceTaylor` as `g : valRing ν` together
  with an equation for the value `(g : F')`; if the element of F′ is not in the valuation ring, no such `g` exists
  and the clause is empty. Under the hypotheses (a shift at least s) the elements are in the ring.
- **Junk values.** `z ^ (-s)`, `z ^ N`, `z ^ (w i)` are integer powers in a field with z ≠ 0 (ν z = 1 ≠ ⊤). In
  `PlaceRegular`, τ ≠ 0 is the hypothesis `ν τ ≠ ⊤`. `2 • val f` and `e • ν f` are multiples in ℤ ∪ {∞}
  (2 • ⊤ = ⊤; e > 0 is a hypothesis of `LiesOver`). A function that vanishes identically on S has `val = ⊤`: in
  `CurvePoleCells` cell (ii) "z ≡ 0" is the case `val t < 2 • val z` with `val z = ⊤`; cells that need a finite
  order say `= 0` or `+ val t = 0`. Divisions occur only as δ/2 in ℂ. The transcendence degree is a `Cardinal`;
  `r + 1` is a cast. `IsDStable k I` makes the induced derivation exist; without it `IsInduced` may have no
  solution and the statements are empty.
- **The dbar of `IsGraded` is a ℤ-derivation** (additive, Leibniz). There is no instance of a ℂ-algebra on the
  residue field of a valuation subring without the hypothesis that ν is trivial on ℂ, and local instances are
  forbidden. Clause 1 of `IsGraded` gives dbar = 0 on the residues of the constants, so it is ℂ-linear.
- **`let` in the light statements** (`val`, `t`, `x`, `l`, `z`, `w`) are abbreviations inside the proposition; Lean
  prints them as `have`.
- **Not defined** (`definitions.md` #9 lists them): "place over t = 0" as a name (the statements write
  `0 < val t`); m and p of NPN §5 (P2). (P2) is about threefolds and no statement of this lane uses them; the lane
  that states (P2) can write them as conditions on `ν (toFF I (xMean k))` and on ν of D(c ± d).

## 4. Witnesses

Stated, **not proved**:

- `QS.PlaceLemma_witness`: at some constants with δ h_F ≠ 0 the zero ideal is prime, D-stable and moving, its
  function field ℂ(U) carries the induced derivation, which is not 0, and has a place with ν(t) > 0 at which the
  derivation has some shift. The hypotheses of all place statements but `PlaceCurve` and the D-regular ones.
- `QS.PlaceLemma_witness_transversal`: at some constants with δ h_F ≠ 0, ℂ(U) has a transversal place. Expected:
  the order of vanishing along a = 0, with s = −1 (D a = h_F − a² − 2δtc is a unit there, D maps the chart ring to
  itself).
- `QS.PlaceLemma_witness_regular`: at some constants, ℂ(U) with D ≠ 0 has a D-regular place and a nonzero τ of
  positive valuation. Expected at δ = 0: the order of vanishing along a = a₀, a₀² = h_F, since then
  D(a − a₀) = −(a + a₀)(a − a₀). The place lemma has no guard, so δ = 0 is allowed. I know no explicit D-regular
  place at δ ≠ 0.

Why not proved: none is small. Each needs, in Lean, (1) the derivation of the fraction field of the chart ring
(Mathlib has no induced derivation on a localization or fraction field; M170 noted the same), (2) a valuation of
ℂ(t, c, d, a, u, v, η) (for example through an embedding into Laurent series over ℂ(six variables) and
`HahnSeries.addVal`), (3) `IsPlace`: the transcendence degree 7 exactly, and residue transcendence degree 6 exactly
(the upper bound needs the constant-term map), (4) the shift or the transversality for every element of the field.
I estimate 400 to 600 lines; `QS/Proofs/TStarChartDomain.lean` has the embedding of the chart ring into the
rational functions to start from (its lemmas are `private`).

**Not stated:**

- A witness for `PlaceCurve` and for the leaves' common hypotheses without the rows (a moving D-stable prime of
  transcendence degree 1): it would be an explicit algebraic orbit of D in U. None is recorded (M170 says the same).
  With the rows there is none at δ h_F ≠ 0 if (T\*) holds; the leaves are statements of non-existence.
- A tangent place for Lemma 0 (e). The place of `PlaceLemma_witness` is expected to be tangent with s = −2 (the
  component D η has terms with t⁻², and η is a unit there); I did not check the coefficient.
- For `PlaceStatic`, `PlaceLeading` the choice of y, w, K₀, Φ (the ten functions t^{±1}, c^{±1}, d^{±1}, a, u, v, η
  with weights ∓1 for t^{±1}, K₀ = ℂ, the components of D) is described in `PlaceLemma.md` and is not part of the
  Lean witness.

## 5. Why each statement should be true, and its delicate step

I did not prove any of them. "Checked by hand" means I went through the argument on paper while writing the
statement; it is not a proof.

**Place lemma.**
- `PlaceInduced`: D passes to O/I (D-stable), then to the fraction field by the quotient rule, then to a finite
  extension uniquely (characteristic 0, separable). Delicate: nothing mathematical; Mathlib lacks the first two
  constructions.
- `PlaceShift`, part 1 (some shift exists): **the delicate statement of the whole lemma.** The source argues with
  "O_ν is essentially of finite type, so Der(O_ν) is finitely generated", which rests on Zariski's theorem that a
  valuation with residue transcendence degree n − 1 is a prime divisor of a model. This is where "divisorial" is
  used; Mathlib has nothing of it. A route that avoids models: with f_1, …, f_{n−1} lifting a transcendence basis
  of κ and z a uniformizer, ν restricts to the z-adic valuation of K = ℂ(f)(z); D on K has shift at least
  min(ν(D f_i), ν(D z) − 1); and F′/K is finite, so clause E's proof (completions) carries the bound to F′. Parts 2
  and 3 are short and checked by hand (the exact shift exists because D ≠ 0 bounds it above; at it, if no unit has
  ν(δ g) = s then every f with ν(f) ≠ 0 has ν(δ f) = ν(f) + s, using characteristic 0).
- `PlaceGraded`: (a), (b) are the source's three-line computation; (c), (e) checked by hand with `IsTransversal`
  as (T). Delicate only in Lean: elements of the valuation ring as subtype elements, integer powers of z, and that
  n ≠ 0 in κ for an integer n ≠ 0.
- `PlaceRamified`: the source passes to completions and uses the structure of a finite extension of a complete
  discretely valued field of residue characteristic 0 (unramified part generated by a lift β, then w with
  w^e = z ε). Delicate: that structure theory (Mathlib lacks it); for "transversal", that the residue derivation,
  being 0 on κ, is 0 on the finite extension κ′.
- `PlaceStatic`: monomial by monomial. No delicate step; the weights are integers, possibly negative, and Mathlib's
  `weightedHomogeneousComponent` is used with weights in ℤ.
- `PlaceLeading`: clause S and Lemma 0 (b), compared at the smaller of two orders. Delicate: (b) is needed in the
  form "ν(f) ≥ n" (a leading coefficient that is 0), which follows from clauses 1, 2 of `IsGraded` but is not
  clause 3; and in the second part, that D(G(y)) = (D_Φ G)(y) with top part D_top G_N, iterated.
- `PlaceCurve`: the residue field is ℂ (algebraic over ℂ by `IsPlace` with r = 0), every element has an expansion
  in p, and φ is differential because a derivation of ℂ(p) into a field extends uniquely along the algebraic
  extension F′/ℂ(p). Delicate: building φ (completion of a discrete valuation ring with residue field ℂ is ℂ[[p]]);
  and that `Moving` gives δ ≠ 0 on F′ (through injectivity of O/I → F′).
- `PlaceRegular`, `PlaceTaylor`: elementary (Leibniz; generators; the binomial rule; 1/j! is a unit of the
  valuation ring). Checked by hand.
- `PlaceTwisted`: induction with D c = c(u + σ), D d = d(v − σ) (these two are proved from the frozen data:
  `QS.TStar.D_coord_c`, `D_coord_d`), and D u + u² − (D v + v²) = 2η. The last was checked on
  `swarm/M146/attach/rows/field.txt` by comparing the term lists of D_u and D_v (they differ exactly in
  −u², +e against −v², −e). Delicate in Lean: unfolding the frozen tables of D_u, D_v (several dozen terms each);
  X91's derivation bridge (`CertDeriv_witness_chart`) is the tool.

**Curve statements.**
- `CurvePoleCells`: true by M158's computed fan (161 cells of five raw rows, two quadrupole charts for the seven
  cancellation cells, referee's independent re-derivation), with the face lemma. **Delicate, and the heaviest item
  of K2:** there is no certificate format for the fan (M158 REVIEW verdict 9, `certificates.md` kind 12): the
  exhaustiveness of the subdivision of exponent space has to become a checked object; the fan uses the raw rows
  (slope row, C3, W11, W30, W31), so their expression through `J k` is needed; and the passage from Puiseux
  exponents and limits to the valuation conditions of the Lean cells (clauses E, C).
- `CurveNoPoleI`, `CurveNoPoleIII`: the twelve M155 certificates. Delicate: the hand steps of reading 5, most of
  all the first-exponent step (clause P, not stated: §7) and the choice of the uniformizer; the dilation, which
  changes the constants (the checker verifies homogeneity instead); and M172's finding that the Python checkers
  accept some wrong certificates, so the proof has to go through the Lean checkers (INBOX 17:25; the user's
  decision). I cite no "PASS proves the conclusion".
- `CurveNoPoleII`: X75's arclength lemma, then `curve_ii_full.json`. Delicate: the arclength lemma is a hand input
  (M158 REVIEW verdict 5(b)): from t ℓ² → −1 with x, c − d bounded it gives the normal form t = −p²/4, D p = V,
  V(0) = 1 with integral exponents (the Kovalevskaya exponents −1, 0, 0, 1, 1, 2, 2, 3, 4); and the certificate is
  the largest computation of the track (resultants of degree up to 516, `certificates.md` kind 7). The branch
  x_0 = 0 of the certificate is h_F = 0, excluded by the guard.
- `ConstCurvAlgebraic`: X73's resultant 398856092112 of the leading forms of W_11/i and H_03, nonzero for every
  k ≠ 0 and all profiles, so c − d is algebraic over ℂ(x); then every coordinate is. Delicate: the translation of
  X73's section (K = 1; x, u, v) to the chart coordinates and the rows of `J k`; "full degree, so the scaled
  Sylvester determinant is nonzero at every specialization".
- `ConstCurvNoPole`: X73's analysis of a place over x = ∞ (c − d ∼ U x^p: 1 < p < 2, p = 2, p > 2; c − d = O(x)
  with three sub-cases). Delicate: it exists only as X73's script on weight intervals with symbolic exponents; no
  certificate in the M152 or M155 format exists, so one has to be made (kind 12), with the exhaustiveness of the
  case split in p as a checked step. The case c = d identically is covered by the case z_0 = 0 of the source (or
  by M132's helical identity, as the source says).
- `TCurveOfLeaves`, checked by hand: if t is not constant modulo I, then t is transcendental in F (ℂ is
  algebraically closed), F is finite over ℂ(t), and a place of F over t = 0 exists and satisfies `IsPlace`; the
  cells then give a leaf's hypothesis: (i) ⇒ I (ν(x² − h_F) > 0 gives ν(x) = 0; ν(z) ≥ 0 gives ν(c − d) ≥ 0 since
  2(c − d) = z − (δ/2)t); wall ⇒ I (ν(z) < 0 < ν(t) gives ν(c − d) = ν(z)); (ii) ⇒ II; (iii) ⇒ III
  (ν(ℓ + 2x) > ν(x) gives ν(ℓ) = ν(x)). Delicate: the existence of the place with the three properties of
  `IsPlace` (Mathlib: the integral closure of ℂ[t] in F is a Dedekind domain, a prime over (t), its valuation; then
  the residue field is algebraic over ℂ).
- `TConstCurvOfLeaves`, checked by hand: let I be as in `TConstCurv` and moving. By `ConstCurvAlgebraic` the
  transcendence degree is 0 or 1. Degree 0: every function is constant modulo I, so I is not moving (M170's
  `constMod_of_trdegMod_eq_zero`, `not_moving_of_constMod`). Degree 1: if x is constant modulo I, then with t
  constant: a is; D a = h_F − a² − 2δtc gives c (δ ≠ 0, t a unit); D t = t(2(c + d − a) − δt) gives d; D c = c(u + σ)
  gives u, D d gives v; D u = A + η − u² with A free of η gives η; so I is not moving. Otherwise x is
  transcendental and F has a place where x has a pole, against `ConstCurvNoPole`. Delicate: the same existence of
  a place; and "A is free of η" on the frozen table of D_u.

## 6. Lemmas on the definitions (proved, `QS/Proofs/Places.lean`)

They say that the definitions mean what the text says, on the frozen data: `coord_t_mul_curv` (t · curv = 1);
`D_coord_t`, `D_coord_c`, `D_coord_d`, `D_coord_a` (the four short components of D, as in NPN §4);
`ell_eq` (ℓ = 2(a − c − d) + δt); `spin_eq` (z = σ − δt/2); `xMean_eq` (2x = a + (a + δt));
`jetR_one`, `jetS_one` (r_1 = u, s_1 = v); `HasShift.mono`; `IsExactShift.unique`; `residueIndep_empty` (for a
curve, "residue transcendence degree 0" asks only that no element has a transcendental residue);
`IsTransversal.hasShift` ((T) gives the shift); `mem_valRing` (the valuation ring is {ν ≥ 0}).

## 7. Not stated, and why

- **Clause P (the first exponent outside a semigroup)** and **clause T (ii), (iii).** P is about Puiseux series
  S_k ∈ ℂ[[p^{1/N}]] with the Euler derivation, formal jets J_{k,j} as symbols, the formal order of a residual and
  its first variation. Mathlib has `HahnSeries ℚ ℂ` but no Puiseux field with a derivation (`LaurentSeries.derivative`
  is for exponents in ℤ), and the formal expansion over jet symbols is the checker's object, not the problem's.
  T (ii), (iii) are about the jet form R_i^jet of the rows (M146's `rows_jet.txt`), which is not in the Lean data,
  and about the shape of expressions after substitution ("no division by c or d"), a property of the checker's
  transform. Both belong with the soundness statement of the `first_exponent` and `twisted` chart kinds. In the
  problem's objects their content is inside `CurveNoPoleI` and `CurveNoPoleIII` (reading 5).
- **Clause C after its first sentence and Lemma C1** ("every row vanishes coefficient by coefficient; if the
  coefficient equations generate the unit ideal, no such place exists"; the precision rules): certificate
  soundness, immediate from φ of `PlaceCurve` being a ring homomorphism; it belongs with the Laurent chart kind.
- **Clause R (iv)**: a rule for certificates ("is the definition", the source says).
- **Clause F on the completion**, and its last part (the identification with X78's map): reading 2.
- **In clause E**: the formulas D w/w = (1/e)(D z/z + D ε/ε) (a general identity of logarithmic derivatives) and
  φ′ = φ ε̄^{−k}/e (it needs the map κ → κ′ of residue fields; `PlaceRamified` states that the place over a
  transversal one is transversal, which contains φ′ ≠ 0).
- **In Lemma 0 (b)**: the graded-ring form ("Equivalently …"); in (c): "M146's multiplier φ_0 is φ" (a remark:
  with dbar = 0, clause 3 of `IsGraded` is M146's condition).
- **In clause S**: the sentence on Laurent variables (y_i⁻¹ with weight −w_i is the same statement applied to the
  family with y_i⁻¹ added).
- **The zeros of k** and the profile-dependent data of [58f63063] (the brief asks for the pole part in the fan
  form); **the leaves at h_F = 0** (outside the route).
- **A single statement "no pole of type (i), (ii), (iii)" per certificate file**: the leaves are per alternative,
  not per file; the intermediate conclusions of the first-exponent certificates ("x, ℓ, c − d ∈ ℂ[[t]], so t is a
  uniformizer") are not stated separately. If the proof lanes want them as lemmas, in valuations they read: at a
  place as in `CurveNoPoleI` with bounded spin, ν(t) = 1.

What Mathlib lacks for this track: the induced derivation on a quotient, a fraction field and a finite extension;
places of function fields as objects with expansions (existence of a place over a point, Zariski's theorem on
divisorial valuations, the completion as a Laurent series field); the structure of finite extensions of complete
discretely valued fields; Puiseux series with a derivation; Newton polygons.

## 8. Fit: what the users of these statements must supply

- The proofs of the leaves need M163's Theorem A (reading 4) to pass from `J k` to the eight rows.
- `TCurveOfLeaves` and `TConstCurvOfLeaves` need no further statement of the project than the leaves (§5; they
  need the existence of a place over a point of a curve, a standard fact). So the leaves compose to the frozen
  `TCurve` and `TConstCurv`, and with M170's `TStar4OfParts` and `TCore` to `TStar4`.
- `PlaceCurve` gives the expansion for any uniformizer p of any finite extension; the certificates' charts need p
  with t = p^e or t = −p²/4 exactly, so the proof lane adjoins the root and uses `PlaceRamified`.
- `PlaceStatic`, `PlaceLeading`, `PlaceRegular` take the coefficient ring K₀ as a subring of F′ on which ν is 0;
  for the certificates it is the image of ℚ[constants], a subring of ℂ.
- M152 REVIEW's open question 3 (chart-form rows against true-jet rows at D-regular places) is not touched: every
  statement here uses the frozen chart-form rows.

## 9. Germs (INBOX 17:58, for M176)

A formal leaf through a divisor of a surface is a ring homomorphism ψ from the chart ring (or from ℂ(S)) to
K((τ)), K a field containing ℂ, with ψ(D f) = V · d/dτ ψ(f) for some V ≠ 0, that kills `J k`; its kernel is a
D-stable prime of transcendence degree 2, not 1.

- **`Places.lean` carries over for the divisor, not for the germ.** `IsPlace`, `HasShift`, `IsTransversal`,
  `IsDRegular`, `IsGraded`, `LiesOver` are made for any valuation of any field (or ring) with a map δ, in every
  dimension; a prime divisor of a surface is an `IsPlace` of ℂ(S) with r = 1, and `PlaceShift`, `PlaceGraded`,
  `PlaceRamified`, `PlaceStatic`, `PlaceLeading`, `PlaceRegular`, `PlaceTaylor` apply to it as stated. The germ
  itself is not a place of ℂ(S): the valuation f ↦ ord_τ ψ(f) is trivial on ℂ and has values in ℤ, but it is not
  divisorial (`IsPlace.divisorial` fails), and the image of ℂ(S) need not be dense. A germ needs a new object, "a
  differential homomorphism into Laurent series"; it is not in `Places.lean`.
- **The curve leaves do not carry over as stated**: they quantify over primes with `trdegMod I = 1` and places of
  their function fields. But their statements use the place only through `val`. The germ form replaces
  "I, `trdegMod I = 1`, ν, `IsPlace ν`" by "K, ψ, V as above" and `val f := (ψ f).orderTop`; the hypotheses and
  conclusions in `val` stay word for word (`0 < val t`, the cells, "False"). `Moving` becomes V ≠ 0 with ψ not
  constant.
- **The germ forms would imply mine** through `PlaceCurve`: for a place of a curve, φ ∘ `toExt` is such a ψ with
  K = ℂ. So the germ forms are the more primitive statements, and `PlaceCurve` is the bridge already stated.
- **What changes in the proofs, as far as I can see** (not checked): the sources' arguments for the cells and the
  three alternatives are formal in the series (the face lemma, the first exponent, the coefficient equations), so
  they should hold for germs. Three things differ. (1) The coefficient field K is no longer ℂ: leading
  coefficients lie in K (for a germ over the generic point of the divisor, in its function field), so "choose the
  uniformizer by Hensel", "W_0 = ±1 by hand" and the rational-exponent arguments need K algebraically closed or a
  finite extension, and the dilation normalization needs a square root in K. (2) Integrality of exponents: for a
  curve place the series are Puiseux in t automatically; for a germ ψ(t) is some Laurent series in τ, and one first
  has to pass to a uniformizer with t = τ^e exactly (possible when ψ(t) ≠ 0 has finite order, after a root). (3)
  `TCurveOfLeaves` has no analogue: on a curve the place over t = 0 exists because t is not constant; for germs
  the K4 argument has to produce the germ with `0 < val t` itself. X75's arclength lemma and M158's fan were
  written for places of algebraic curves; whether each step uses only the series is the transfer M176's brief
  names as a possible gap, and I did not check it.

## 10. Rules and process

- One English file for several Lean statements of one fact (see §1): the rule says one file per statement.
- "Prove these witnesses if your brief allows": allowed here, not done, because they are not small (§4). A rule
  could say what to do in that case; I stated them and left `sorry`.
- The worktree had no `lean/.lake/build`; I copied the main checkout's (the WM recipe of commit a619295). After
  that, 2 GB and one core block were ample.
- `lean/scratch/M174.lean` (prints of the elaborated statements) is not in git.
- INBOX: 17:25 (the Python checkers of M152, M155: §5, no "a PASS proves the conclusion"), 17:58 (germs: §9),
  18:07 (the kernel's hash of large `Nat` literals: it does not touch this lane; the only kernel reductions here
  are `factors n` for thirteen small n in `QS/Proofs/Places.lean`, and that file builds in 2 s).
