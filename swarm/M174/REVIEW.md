# Statement review of M174 (track K2): the place lemma (careful), the curve leaves and compositions (light)

Referee, 9 Dec 2026, 18:15 to 18:40, worktree `~/Code/mhd_wt/M174` at the lane's last commit `0900c51`, cores 8-11,
2 GB (enough for everything; the whole check took 1.5 min). Tiers as the user set them (9 Dec):
`rules/lean/STATEMENT_REFEREE_CAREFUL.md` for `QS/Defs/Places.lean`, the ten place-lemma statements and their three
witnesses; `rules/lean/STATEMENT_REFEREE_LIGHT.md` for the other eight statements.

Files of this review: `review/back_translation.md` (blind step, written 18:23 before reading the English text, the
brief or the report; one dated correction appended), `review/blind/` (the packet), `review/check.txt` (the check),
`review/lean/Proposed.lean` (the proposed new statements; it typechecks), `review/ray/` (the scripts and outputs of
§3: a moving algebraic orbit at zero constants).

## 1. Verdicts

| Statement | Tier | Verdict |
|---|---|---|
| `QS/Defs/Places.lean` (the definitions) | careful | FAITHFUL |
| `QS.PlaceInduced` | careful | FAITHFUL |
| `QS.PlaceShift` | careful | FAITHFUL |
| `QS.PlaceGraded` | careful | FAITHFUL |
| `QS.PlaceRamified` | careful | FAITHFUL |
| `QS.PlaceStatic` | careful | FAITHFUL |
| `QS.PlaceLeading` | careful | FAITHFUL |
| `QS.PlaceCurve` | careful | FAITHFUL (its hypotheses can be met: §3; a witness is proposed, edit 2) |
| `QS.PlaceRegular` | careful | FAITHFUL |
| `QS.PlaceTaylor` | careful | FAITHFUL as a statement on the valuation ring (the restriction is ambiguity A2) |
| `QS.PlaceTwisted` | careful | FAITHFUL |
| `QS.PlaceLemma_witness`, `_transversal`, `_regular` | careful | FAITHFUL (all three true; stated, not proved; optional edit 3) |
| `QS.CurvePoleCells` | light | **FAITHFUL AFTER EDITS** (edit 1: an `h_F` lost in de-normalizing M158's `X = 2L`) |
| `QS.CurveNoPoleI`, `QS.CurveNoPoleII`, `QS.CurveNoPoleIII` | light | FAITHFUL |
| `QS.ConstCurvAlgebraic`, `QS.ConstCurvNoPole` | light | FAITHFUL |
| `QS.TCurveOfLeaves` | light | FAITHFUL; plausibly true (§4), with or without edit 1 |
| `QS.TConstCurvOfLeaves` | light | FAITHFUL; plausibly true (§4) |

## 2. Careful tier: blind back-translation against the sources

The back-translation (`review/back_translation.md`) unfolds every definition to Mathlib (valuation subring = {ν ≥ 0};
`LaurentSeries.derivative` = `hasseDeriv 1`, the usual d/dX; `weightedHomogeneousComponent` with ℤ weights of any
sign; `Algebra.trdeg` a cardinal) and decodes the frozen field from `TStar4.lean` (t' = t(2c+2d−2a−δt),
c' = c(u+σ), d' = d(v−σ), a' = h_F − a² − 2δtc, u' − v' = 2η − u² + v²). Read blind, each statement is true
mathematics: PlaceShift (1) and PlaceRamified rest on classical theorems (Zariski: residue transcendence degree
n − 1 makes the valuation divisorial, so O is essentially of finite type; regular derivations stay regular through
tame extensions in residue characteristic 0), the rest are short computations. None is trivially true through a
junk value: `FractionRing` is used only at primes; every `z ^ n` has ν(z) = 1 (or n ∈ ℕ); ⊤ is excluded where it
matters (`IsTransversal`, `LiesOver` with e > 0); the ℂ-structure of F' is tied to K's by `IsScalarTower` in every
statement; δ̄ is a `Derivation ℤ` but is ℂ-linear by clause 1 of `IsGraded`. "Divisorial" in `IsPlace` is
essential: without it PlaceShift (1) is false (ν(f) = ord_x f(x, eˣ) on ℂ(x, y), δ = ∂_y, has no shift).

Against `swarm/M152/lemma.md` §0 to §6, `swarm/M155/lemma_addendum.md` (T), `swarm/M146/lane/result.md` (T) and
the English text `lean/statements/PlaceLemma.md` (whose quotes I checked against M152 and M155):

- **Setting, PlaceInduced.** "D extends uniquely to F'": the Lean says it for every finite ℂ-compatible field
  extension of Frac(O/I). Equal.
- **IsPlace** is the source's place (discrete, trivial on ℂ, normalized, residue trdeg = dim S − 1 = trdeg F' − 1).
  On curves the divisorial clause is automatic (Abhyankar), so reading 16 changes nothing.
- **IsTransversal** is M146's (T) at k = s + 1, word for word (reading 9, checked). **IsGraded** is Lemma 0 (a),
  (b) exactly; under `HasShift s` the pair (δ̄, φ) is unique, so ∃ and ∀ over it agree.
- **PlaceShift**: "every derivation has some shift" (for D only; reading 8: harmless, no clause uses another
  derivation), (d), and the dichotomy transversal / tangent at the exact shift (needs D ≠ 0, which the Lean adds;
  the source omits it but there is no exact shift otherwise). The source's "the two may be combined only on
  surfaces" is not stated; its content for curves is PlaceCurve part 2.
- **PlaceGraded**: (a), (b), (c), (e). (e) with M146's D'O ⊆ O (reading 10): right; without it D' induces no map of
  κ. The Lean's D' is any function with δ = z^s D', hence z^{−s}δ, a derivation.
- **PlaceRamified**: clause E's four claims, equal. The formulas for φ' and Dw/w are not stated (harmless).
- **PlaceStatic**: clause S with lifts η_i ∈ F' of the leading coefficients; "residue = P̄_N(η)" as a congruence
  (reading 11). Equal.
- **PlaceLeading**: clause G, both parts; "G ∈ I(S)" as "G(y) = 0" (reading 12) is more general and is what the
  proof uses (every polynomial representation of an element of I(S) is covered). I re-derived the second part: it
  holds for every s and for ℤ weights of any sign.
- **PlaceCurve**: clause C's first sentence; F̂' = ℂ((p)) rendered as an injective, order-preserving, dense
  embedding φ with φ(p) = X (reading 14). Equal; ν(Dp) = s + 1 follows from transversality.
- **PlaceRegular**: clause R (i)-(iii) (reading 13). In (iii) the source's conclusion P̄_m(ȳ, ∂̄ȳ, …) = 0 is stated
  as ν(ev P_m) > 0; the identification of the residue of D^j y_i with ∂̄^j ȳ_i is PlaceGraded (a) at s = 0. Not
  stated and not in the lane's list: the end of (iii), "so 1 ∈ (P_m's, their ∂-prolongations, inequations)
  excludes the place"; it is a two-line corollary of (i)-(iii) (ev(∂P_m) = δ(ev P_m) ∈ 𝔪). Harmless.
- **PlaceTaylor**: clause F on O instead of Ô (reading 2 of the lane: weaker). See A2.
- **PlaceTwisted**: clause T (i) as identities in the chart ring (reading 15). I checked them by hand from the
  decoded field (D c = c(u + σ), D d = d(v − σ), R₂ − S₂ = 2η); A = (r₂ + s₂)/2 is then NPN §4's definition of A.

**The lane's readings that change a theorem** (result.md §2, items 1, 2): both correctly flagged and both acceptable.
Item 1 (no rows) makes the ten statements stronger than the source as written and equal to what its proofs prove;
it is also what keeps them from being vacuous (with the rows and δh_F ≠ 0 they are, if (T*) holds). Item 2 (F on
O) is the one real weakening (A2). Items 8 to 17: checked, they do not change the statements.

**Differences the lane did not flag:** the omitted end of R (iii) (above). Nothing else.

## 3. Witnesses and vacuity

The three witnesses are true (blind §2, with one correction: the D-regular place is a = a₀ at δ = 0, as the lane
says, not t = 0, where D has a pole). They are stated, not proved; I agree they are not small (induced derivation on
a fraction field, a valuation of ℂ(t, c, d, a, u, v, η) with its residue transcendence degree).

Statement by statement, the hypotheses can be met: [H] with a place (witness 1); transversal (witness 2);
D-regular, with τ (witness 3, and then ν(δτ) ≥ ν(τ) automatically); PlaceRamified with e = 1 (and e > 1 by
K(√t)); PlaceStatic and PlaceLeading trivially (r = 0) and meaningfully (the ten coordinates). Not witnessed:

- **PlaceCurve** (a moving D-stable prime of transcendence degree 1). The lane says none is recorded. **One
  exists**: at all fourteen constants zero the field is weighted homogeneous of degree 1 (weights t −2; c, d, a, u, v
  1; η 2), so a point with D(X₀) = E(X₀), E the weighted Euler field, lies on an invariant scaling orbit. Such a point
  is X₀ = (t, c, d, a, u, v, η) = (−1/4, −1/2, −1/2, 0, 1, 1, 0), and the orbit X(λ) = (−1/(4λ²), −λ/2, −λ/2, 0, λ,
  λ, 0), λ ∈ ℂ*, lies in U, with D = λE ≠ 0 on it (checked exactly, `review/ray/check_point.txt`; found by
  `ray2.py`). Its ideal I = (a, η, c − d, u − v, 2c + u, 4tu² + 1) is prime (O/I ≅ ℂ[c^±1]), D-stable (D is
  tangent), moving, of transcendence degree 1. So PlaceCurve is not vacuous. Edit 2 states the witness.
- **Lemma 0 (e)** (a tangent place). Witness 3's expected place (a = a₀ at δ = 0) is also tangent: D' = δ, s = 0,
  and D t = 2t(c + d − a₀) is a unit there. Edit 3 (optional) adds that to the witness.

So no careful statement is possibly vacuous.

## 4. Light tier

Read beside `swarm/M158/result.md` §0-§2, `swarm/X73/constant_curvature.md` and the lane's dictionary (result.md
§2 items 3-7), which I accept: the guards δh_F ≠ 0 on alt. 2, 3 (brief), the four rows `J k` (formally stronger
than the certificates until M163's Theorem A is in Lean; flagged), the leaves as conditions on valuations of places
of F (dilation-invariant forms: t x², t ℓ², t z², ℓ/x are weight 0).

- **CurvePoleCells, cell (ii), branch x → 0: wrong normalization.** M158's table is at h_F = 1 (dilation weight 2).
  There "X = 2L" (x ∼ XT, ℓ ∼ L/T). The slope row Dx = h_F − x² + βtz with D = −(ℓ/2)θ gives, at this cell,
  −LX/2 = h_F, so with L² = −1 the relation is **X = 2h_F L**; X has weight 2 and L weight 0
  (`swarm/M158/fan/weights.txt`), so X = 2L is not dilation-invariant. The Lean writes `x - 2 * t * l`, i.e. X = 2L at
  every h_F. Consequence: the statement is still true (M158: the m = −1 cells hold no place at h_F ≠ 0, by
  `curve_ii_full`), but it is no longer a consequence of the fan alone; its proof would need CurveNoPoleII's
  certificate. Every other cell is de-normalized correctly (x² − h_F; ℓ − x, ℓ − 2x, 3ℓ − 4x, ℓ + 2x; t z² − 4,
  t ℓ² + 1, 9tx² + 1, 583tx² − 5, 57904tx² + 3711, 14476tz² + 119795 are weight 0). Edit 1.
- **CurveNoPoleI, II, III**: the certificates' case splits as valuation conditions; faithful to the sources as the
  lane reads them. (I: X² = h_F follows from the slope row at x, ℓ bounded, so "x bounded" loses nothing.)
- **ConstCurvAlgebraic, ConstCurvNoPole**: X73's two halves in chart form; faithful ("x moves" is recovered from
  `Moving` as the lane says: t and x constant force a, c, d, u, v, η constant; the last step uses that η enters
  D_u only through the term η, with coefficient 1, which the decoded table confirms).
- **TCurveOfLeaves: plausibly true.** If t is not constant mod I it is transcendental over ℂ, so F has a place with
  ν(t) > 0 (an `IsPlace`, r = 0). Each cell gives a leaf's hypothesis: (i) ⇒ I (val(x² − h_F) > 0 and h_F ≠ 0 give
  val x = 0; 2(c − d) = z − δt/2 gives val(c − d) ≥ 0); wall ⇒ I (val z < 0 < val t gives val(c − d) = val z);
  (ii) ⇒ II (either branch has val x ≥ 0; val z ≥ 0); (iii) ⇒ III (val(ℓ + 2x) > val x gives val ℓ = val x). The
  x → 0 relation of cell (ii) is not used, so edit 1 does not touch the composition.
- **TConstCurvOfLeaves: plausibly true.** Degree 0 is not moving; degree 1 with x constant forces every coordinate
  constant (δ ≠ 0, t a unit; D_u has η with coefficient 1, from the decoded table); otherwise x is transcendental and
  has a pole somewhere, against ConstCurvNoPole.

## 5. Exact edits

1. **`lean/QS/Statements/CurvePoleCells.lean`** (needed). Line 41, replace
   `(val x = 0 ∨ (2 • val x = val t ∧ val t < 2 • val (x - 2 * t * l)))) ∨`
   by
   `(val x = 0 ∨ (2 • val x = val t ∧ val t < 2 • val (x - algebraMap ℂ ChartRing (2 * k.hF) * t * l)))) ∨`
   and in the docstring, line 21, "vanishes to order 1 with `X = 2L`." by "vanishes to order 1 with `X = 2 h_F L`
   (M158's `X = 2L` at `h_F = 1`)." In `swarm/M174/result.md` §2 item 6 (a), "(x → 0, X = 2L)" by
   "(x → 0, X = 2h_F L)". (Typechecks: `review/lean/Proposed.lean`, `cellIIx`.) Alternative if the user prefers:
   drop the relation, `(val x = 0 ∨ 2 • val x = val t)`; the composition needs no more.
2. **New file `lean/QS/Statements/PlaceCurve_witness.lean`** (recommended), with a row `draft M174` (careful), proof
   `sorry` in `QS/Proofs/PlaceCurve_witness.lean`, and a line under Witnesses in `PlaceLemma.md`:
   ```lean
   /-- Witness for `QS.PlaceCurve`: a moving `D`-stable prime of transcendence degree 1 with a place.
   Expected at all fourteen constants zero, with the ideal (a, η, c − d, u − v, 2c + u, 4tu² + 1) of the
   scaling orbit (t, c, d, a, u, v, η) = (−1/(4λ²), −λ/2, −λ/2, 0, λ, λ, 0) (M174 REVIEW §3). -/
   def PlaceCurve_witness : Prop :=
     ∃ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime ∧ IsDStable k I ∧ Moving k I ∧
       trdegMod I = 1 ∧ ∃ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν
   ```
   (header and namespace as in the other witnesses; an explicit form, `PlaceCurve_witness_explicit`, is in
   `review/lean/Proposed.lean`). In `PlaceLemma.md`, replace the bullet "Not stated: a witness for Statement 4. …"
   accordingly.
3. **`lean/QS/Statements/PlaceLemma_witness_regular.lean`** (optional): replace the last line
   `∃ τ : FunctionField ⊥, 0 < ν τ ∧ ν τ ≠ ⊤`
   by
   `(∃ τ : FunctionField ⊥, 0 < ν τ ∧ ν τ ≠ ⊤) ∧ ∃ g : FunctionField ⊥, 0 ≤ ν g ∧ ν (δ g) = 0`
   (the regular place is tangent: witnesses Lemma 0 (e) with D' = δ, s = 0), and in `PlaceLemma.md` drop "Not
   stated: a tangent place for Lemma 0 (e)" in favour of this. (Typechecks: `PlaceLemma_witness_regular'`.)

No edit to the ten place-lemma statements or to `Places.lean`.

## 6. Ambiguities for the user

- A1. Place lemma without the rows (stronger than the source as written, equal to its proofs; not vacuous): accept.
- A2. Clause F on the valuation ring O, not its completion Ô (weaker): accept now; the proof lanes of [0d12eb98]
  5(a), 5(b), which use F, must confirm that the flow on O suffices or ask for the Ô form.
- A3. "Every derivation has some shift" for D only: accept (no clause uses another derivation).
- A4. Cell (ii)'s x → 0 relation: X = 2h_F L (edit 1, recommended: keeps M158's content) or drop it.
- A5. The PlaceCurve witness (edit 2) and the tangent clause of witness 3 (edit 3): recommend both.
- A6. Witnesses stated, not proved, although the brief allowed small proofs: accept (they are not small).

## 7. The check

`lean/check.sh` on `0900c51`: **PASS** (`review/check.txt`, identical to the lane's `swarm/M174/check.txt`):
92 rows, 70 frozen, hashes match; 0 forbidden constructs; build exit 0, 31 sorry declarations, all whole proofs in
`QS/Proofs/` (21 of them this lane's); axioms standard. No data file in this lane. 2 GB was enough.

## 8. What bears on other lanes and the graph

- **At all-zero constants the four-row system has a moving algebraic orbit with t not constant.** The four frozen
  rows vanish on the orbit of §3 (exact, `review/ray/rows_on_orbit.txt`; control: they do not vanish off it,
  `rows_control.txt`), and the orbit is D-invariant, so J(0) ⊆ I. So the guard δh_F ≠ 0 of `QS.TCurve` (and of
  (T*)) cannot be dropped at k = 0; this is outside the route (δ = h_F = 0) and not a counterexample to anything
  stated. Whether the eight rows R0..R7 also vanish there I did not check. Its place over t = 0 (λ = ∞, uniformizer
  p = 1/λ) is a type (ii) pole in exact normal form: t = −p²/4, D p = −1, ℓ = 2/p, so tℓ² = −1, with x ≡ 0 and
  c − d ≡ 0. So it meets every hypothesis of `QS.CurveNoPoleII` except the guard, and it is the branch x₀ = 0
  (h_F = 0) of `curve_ii_full` that M158 reports: a consistency check of that certificate, and a ready positive
  control for curve-leaf witnesses and for M176's germ forms (an explicit germ in p with V = −1). Its kind (M146's
  "ray solution" D(X₀) = μE(X₀)) suggests looking for such orbits at other constants of weight 0 (ω_F, λ_FF, μ_FFF
  keep the homogeneity).
- **M176** (germ forms of the curve leaves, result.md §9): carry edit 1 into any germ form of CurvePoleCells.
- **M163's Theorem A** remains needed by every curve leaf (rows `J k` against the eight rows), as the lane says.
- No change to the graph is proposed beyond recording the zero-constant orbit if the orchestrator wants it (exact
  check, internally checked).

## Note, 09 Dec 2026 18:39 (the orchestrator's request to apply edits 1-3)

Not applied. The orchestrator asked me to apply edits 1, 2 and 3 of §5 in the worktree; the permission system denied
the first write (to `lean/QS/Statements/CurvePoleCells.lean`), which lies outside the files my brief lets me write
(this file and `review/`). No Lean file, register row, `PlaceLemma.md` or `result.md` was changed; the worktree is as
the lane left it at `0900c51`, so the check of §7 (PASS) still describes it and was not rerun. The edits stay as
written in §5; applying them needs the user's permission or another agent.

**Orchestrator, 9 Dec 19:16.** With the user's go, the orchestrator applied edits 1, 2 and 3 of §5 as written (edit 1
with `X = 2 h_F L`), together with the matching docstring of `PlaceLemma_witness_regular` and the witness bullets
of `PlaceLemma.md`. `lean/check.sh` on the worktree: PASS.

## Addendum, 09 Dec 2026 19:25: the applied edits (commit a7cdf11, identical on `swarm`)

**FAITHFUL.** Edits 1-3 are §5 as written: the `CurvePoleCells` line, its docstring and `result.md` §2 item 6(a)
(X = 2 h_F L); `PlaceCurve_witness` with its `sorry` proof, its careful `draft M174` row and its `PlaceLemma.md`
bullet, which replaces "Not stated: a witness for Statement 4" correctly (weights, orbit, prime ideal); the tangent
clause of `PlaceLemma_witness_regular`, which replaces "Not stated: a tangent place". The two additions not written
out in §5 are right: the docstring sentence (Lemma 0 (e) with D' = δ, s = 0: `IsDRegular` plus ν(δg) = 0 for some
g with ν(g) ≥ 0 is exactly its hypothesis) and the English of the regular-witness bullet. One imprecision, copied
from my own §3, optional to fix (English only, no change of meaning): in `lean/statements/PlaceLemma.md`,
"$Dt=2t(c+d-a_0)$ is a unit there" should read "$Dt=2t(c+d-a)$ is a unit there (its residue $2t(c+d-a_0)$ is not
zero)"; as an identity D t = 2t(c + d − a) at
δ = 0, and 2t(c + d − a₀) is only its residue on a = a₀. No Lean run needed: the Lean text is what
`review/lean/Proposed.lean` typechecked, and the check passed on the merged result.
