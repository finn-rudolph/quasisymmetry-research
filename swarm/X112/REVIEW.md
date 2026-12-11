# Proof review of X112: the threefolds (R20, K3)

Proof referee, 10 Dec 2026, about 18:15 to 18:55. Worktree `~/Code/mhd_wt/X112`, branch X112, commit `f94c429`, clean
before the review (only `swarm/X112/REVIEW.md` and `swarm/X112/review/` added; nothing committed). Cores 12-15,
`SW_MEM_GB=3`.

## 1. The check

`SW_CORES=12-15 SW_MEM_GB=3 swarm/sw lean X112 lean/check.sh` on `f94c429`: **PASS**, exit 0. Log:
`review/check_f94c429.txt`.

- Register and hashes: 190 rows, 190 frozen, all hashes match. The lane touched no file in `QS/Defs/`,
  `QS/Statements/`, `QS/Data/`, no register row (diff against the merge base `6f2dc95`: 52 new files in `QS/Lib/`,
  the six proof files of the brief, `swarm/X112/`).
- Forbidden constructs: 0 hits. Every `maxHeartbeats` (19, at most 2400000) has its comment.
- Build: exit 0. **The worktree's build was up to date** (8416 jobs replayed, nothing recompiled), so the check's
  build step did not re-elaborate the lane's files; section 2 does.
- Axioms: 7604 declarations checked; only `propext`, `Quot.sound`, `Classical.choice`, and `sorryAx` in
  `QS/Proofs/` and `QS/Lib/`.
- Comparator: not asked.

## 2. My additions to the check

**Re-elaboration from source.** `review/reelab.sh` runs `swarm/sw lean X112 lake lean <file>` on each of the 58 files
the lane added or changed, one at a time, under the 3 GB cap (`lake lean` writes no `.olean`; the imports are the
worktree's built modules). It records the exit status, the wall time and the peak of the run's cgroup
(`memory.peak`, the quantity the cap counts; olean pages already in the page cache are charged elsewhere, so this is a
lower bound on the process's resident size). Table: `review/reelab.tsv`; logs not kept.

- **56 of 58 elaborate without error** (24 min in all). The `sorry` warnings fall exactly on the seven named lemmas
  (and on the imported `PlaceInduced`, `NineRowsGenericFibre`); no other.
- The heavy ones: `VelocityFaceChecks` 279 s, 2.6 GB; `RadialSeedSample3` 203 s; `RowWeightTables` 141 s;
  `RadialSampleChunks` 124 s; `VelocityTorusFirst` 51 s, 2.6 GB; `VelocityTorusSeeds` 2.1 GB;
  `VelocityTorusXiSecond` 2.1 GB. Everything else under 1.5 GB.
- **Not re-elaborated: `VelocityTorusW12Second` (`torusCompare 5`) and `VelocityTorusW21Second` (`torusCompare 8`).**
  Each is one `decide +kernel`, already split as far as it goes; each was killed by the 3 GB cap after about 30 s
  (exit 3, unfinished, not a Lean error). For these two the evidence is the check's build step (their compiled
  modules are up to date with the source, built by the lane under its 6 GB cap) and the axiom audit, not my run.
  `MEMORY: VelocityTorusW12Second, VelocityTorusW21Second, more than 3 GB each.`

**Generators.** The four generators (`swarm/X112/{field_words,radial_samples,radial_tops,boundary_polys}.py`), run on
a scratch copy with the frozen `QS/Data/TStar4.lean` (sha256 `6c21b94f…`, as in its register row), reproduce all ten
generated files byte for byte (`sha256sum -c` against `swarm/X112/outputs.sha256`: 10 OK). The M173 lint
(`swarm/M173/review/lint64.py`): only `VelocityFaceCertificate.lean` has integers ≥ 2^64 (314 of 1618, in 227 low-64
classes, largest class 2; largest 2-adic valuation 19): no sign of the kernel hash pitfall. `review/regen_lint.txt`.

## 3. Status table (the six statements of the brief)

| Statement | Status at `f94c429` |
|---|---|
| `QS.VelocityBoundary` | **proved** |
| `QS.RadialDepths` | **proved** |
| `QS.ThreefoldDimension` | `sorry`: `QS.NineRowsGenericFibre` (frozen, other lane), `QS.PlaceInduced` (see below), `QS.fourfold_has_transcendental_boundary_slope` (new) |
| `QS.ThreefoldDominance` | `sorry`: `QS.PlaceInduced`, `QS.no_threefold_over_position_surface` (new) |
| `QS.CollisionFirstLayer` | `sorry`: `QS.TStar.Grading.collision_axis_equations`, `.collisionFormalPivot`, `.collision_centered_coefficients` (all new) |
| `QS.CollisionBoundaryOrders` | `sorry`: `QS.TStar.Grading.collisionFormalPivot`, `.lineFactor_coefficients`, `.lineFactor_axis` (all new) |

`QS.PlaceInduced` is `sorry` in this worktree only: the branch starts at `6f2dc95`, before X109's proof
(`878cd2f`, on swarm, a full proof; I read the file there). After the merge `ThreefoldDimension` should depend on
`NineRowsGenericFibre` and the fourfold lemma, `ThreefoldDominance` on `no_threefold_over_position_surface` alone. I
did not build the merge; `git merge-tree swarm X112` reports no conflict, and the lane's new declaration names do not
coincide with any new name on swarm (the nearest: `QS.TStar.fieldCoord` on swarm, `QS.TStar.Grading.fieldCoord`
here).

Downstream (from the same table): `TCore`, `TStar4` now list the two new threefold lemmas in place of the two
statements.

## 4. The `sorry` lemmas

Seven new lemmas, each a whole-proof `sorry` with an exact statement. Four are genuine reductions; three restate a
conjunct of their target.

**`fourfold_has_transcendental_boundary_slope`** (`QS/Proofs/ThreefoldDimension.lean`, private). Under the
hypotheses of `ThreefoldDimension` with the rows, dim B = 2 and trdeg = 4: a characteristic-zero extension L of the
position field B and (u, v, η) ∈ L, G ∈ B with the nine boundary forms vanishing at (1, u, v, η, G) and u or v
transcendental over B.
- Exact: it is X88 §5's step "every point of the line at infinity of the velocity plane is the image of a point
  with h = 0, and infinitely many of them have a ≠ 0", read at the generic point of that line in the chart a = 1.
  G is existential, where the source has G = g/(16tcd) ∈ B: weaker, so harmless.
- Its conclusion is refuted by the proved `velocity_face_slopes_algebraic` (the face ideal forces uv = 0,
  u + v = 4G/3), so the lemma is true exactly when its hypotheses are inconsistent: it is as true as X88 (III)
  (graph bd5c8b3e, proved; rows 0-8 by M160 REVIEW 5), and logically equivalent, given `VelocityBoundary.proof`, to
  its one user `no_fourfold_over_position_surface`. That is the shape of any lemma that supplies the contradicting
  object; it does not restate the target. It isolates the geometric half (closure, properness or the lane's integral
  alternative, a ≠ 0 from dt ≠ 0) and leaves the algebraic half, which is proved. Around it the lane proved the
  tangent bound dim S ≤ 2 dim B (from row 0 alone, no profile guard), the cases dim B ≤ 1, and the whole second
  conjunct.
- Hypotheses: all supplied by its user. **Verdict: accepted.**

**`no_threefold_over_position_surface`** (`QS/Proofs/ThreefoldDominance.lean`). D-stable prime with rows 0-8, t not
constant, dim B = 2 ⇒ trdeg ≠ 3 (with `hv : VelocityBoundary`, supplied by its proof).
- Exact: the curve-fibre case over a position surface, which is M148's theorem proper (M148 REVIEW verdict 1,
  ACCEPTED, with R_0..R_7; M160 §3 table, "dominance … yes" for rows 0-8; graph 5d4db2d5, proved). The case
  dim B ≤ 1 (by the tangent bound) and "not dominant ⇒ dim B ≤ 2" are proved around it.
- Smaller than its target, plausibly true. **Verdict: accepted.** It carries the whole of M148 Props. 1-6, so it is
  large; splitting it along M148's propositions (boundary types, type (a), types (b)-(c)) is the next step.

**`collisionFormalPivot`** (`QS/Lib/CollisionFirstCoefficients.lean`). δ = 1, h_F ≠ 0, every torus position ⇒ a
unique formal pivot correction over ℂ[[z]].
- Exact, and stronger than either target needs (no condition on g; all positions), so one lemma serves both:
  `CollisionFirstLayer` needs it at g ≠ 0 and all positions, `CollisionBoundaryOrders` at all g on the two lines
  (`linePivot_unique` checks the two lines lie in the torus).
- Plausible: M162 REVIEW A1, the formal pivot solve has a profile-free Jacobian of depth 0, numeric (det 8230118400),
  so the six linear equations have an invertible constant term in z at every position and profile; the h⁰ conditions
  are the velocity boundary (u = x, v = U − x, η = x − U/2 lie on the a = 1 face). I did not recompute the Jacobian
  in Lean's normalization. **Verdict: accepted.**

**`lineFactor_coefficients`** (`QS/Lib/CollisionLineFactors.lean`). On both lines: r₀ and r_U vanish below z⁵,
[z⁵] = −9k/4 for both, and at k = 0 the four z⁶ factor values.
- Exact: M165 Lemma 12(b) and the remark "the two factors separately" (values identical in the statement). The norm
  identity Φ = r₀ r_U, the vanishing ranges, the z¹⁰ and z¹² coefficients and the three orders are proved from it.
- Smaller, plausibly true (graph 80f59c90). **Verdict: accepted.**

**`collision_axis_equations`** (`QS/Lib/CollisionFirstCoefficients.lean`). This is the fifth conjunct of the frozen
`CollisionFirstLayer` (Part 1: g = 0, z = 1, the pivot ∃!, s₀, v₀, e₀ and all 24 residuals) word for word, with the
lane's witnesses c = `collisionC`, κ = `collisionKappa`.
- The witnesses are right: all 24 cᵢ equal the coefficients of `swarm/M162/q/axis_k.txt`, all 24 κᵢ the k-coefficients
  of B⁽¹⁾ in `swarm/M162/review/q1_indep.txt` (checked by hand, row by row, including the t-parts 2cᵢt(2C − 2D − 3W)).
  The lane proved the other four conjuncts (c₁, κ₁, κ₂, the zero set `{0,3,6,15,16,17}`, by kernel).
- Exact and true as far as M162 Q1(a) and A3 (ACCEPTED). **Verdict: restatement.** It is smaller than the target only
  by those four conjuncts; the whole content of Part 1 sits in it. A reduction would split it into the invertibility of
  the 6×6 pivot system at g = 0, z = 1 (a determinant that is a nonzero Laurent monomial) and the 24 residual
  identities, as polynomial identities over ℚ[t^±, c^±, d^±, profiles] (X106's `NZeroC7AxisAccept` covers nine of them
  at g = K = 0 only).

**`collision_centered_coefficients`** (same file). The sixth conjunct of `CollisionFirstLayer` (Part 2, through
depth 9) word for word with r = `collisionC i`, without its ∃! (which `collisionFormalPivot` supplies).
- Exact, true as far as M162 Q1(b) (A2, ACCEPTED). **Verdict: restatement** (only the ∃! is split off).

**`lineFactor_axis`** (`QS/Lib/CollisionLineFactors.lean`). The g = k = 0 conjunct of `CollisionBoundaryOrders`
(nine Aᵢ = 0, ∂_h s₀ = 0, Bᵢ ∈ ℚβ, [z³]B₁ = 18 on (3,5)), less Φ = 0 and order ⊤, which follow in one line.
- Exact (M165 Lemma 12(d); 4c₁(C − D) = 4·(−9/4)·(3 − 5) = 18 checked), true as far as the source.
  **Verdict: restatement.**

The three restatements are honest (the status table names them, and `result.md` says what each needs), cost nothing
at the merge, and are not wrong; but `CollisionFirstLayer` has had no reduction beyond its witnesses, and the g = k = 0
part of `CollisionBoundaryOrders` none.

## 5. GAPs

The lane reports none, and I found none: every step it left open is a step of an accepted source (X88 §5, M148,
M162 Q1, M165 Lemma 12), and the departures are improvements, not changes of mathematics:
- `ThreefoldDimension`'s second conjunct from `NineRowsGenericFibre` (no Hilbert polynomials), as X95 suggested; the
  23/21 bound is vacuous there, as X95 noted.
- The tangent bound needs only row 0 and D-stability, with no profile guard (X88 §5 uses the same row; the Lean
  makes the weaker hypothesis explicit).
- In `VelocityBoundary` the guard δh_F ≠ 0 is unused in parts (ii) and (iii) (`velocityField_degree_le`,
  `velocityField_eq`, `torusFormula_of_checks` take any constants; X95 had seen it for (iii)).

## 6. Proposed changes to frozen statements

None proposed by the lane; none from me.

## 7. Other observations

- **Generated data outside `QS/Data/`.** The ten generated files sit in `QS/Lib/` with their generators in
  `swarm/X112/` and hashes in `swarm/X112/outputs.sha256`, not in `QS/Data/` + `gen/` + register rows
  (`lean/README.md`, Data). The check does not see this. They reproduce exactly (section 2); whether to move them
  before the merge is the orchestrator's call.
- **Memory.** The lane's "combined check" (all nine torus comparisons in one module) is gone; of the five split
  modules three fit in 3 GB, the two second-derivative comparisons of `W12`, `W21` do not (section 2). A fresh build of
  this branch, or of swarm after the merge, needs more than 3 GB for those two modules; 6 GB sufficed for the lane.
- The lane's `result.md` is accurate against the check's table.

## 8. For the graph

- `Lean: VelocityBoundary, commit f94c429, check passed`
- `Lean: RadialDepths, commit f94c429, check passed`

The other four are proved except for the named lemmas of section 3; no fact moves on their account.
