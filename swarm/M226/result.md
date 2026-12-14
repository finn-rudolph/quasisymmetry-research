# M226 · Circularity at rank one (companion 16)

**No GAP.** No mathematical issue found. 08 and 12–15 are used exactly as frozen; no frozen statement
needs to change. Both orientations `ε = ±1` and the change to physical units go through as X177/result
§16 says.

| statement | status |
|---|---|
| `QS.OneCircle.rankOneCircle_of : RankOneDisk → TransverseKernelRigidity → BinormalMixedRigidity → BinormalSliceRigidity → RankOneCircle` | **proved**. Axioms: `propext`, `Classical.choice`, `Quot.sound` |
| `QS.OneCircle.circle_of_cover` (explicit form for given units and disk of 12, below) | **proved**, standard axioms only |
| `QS.OneCircle.physical_circle` (the units/orientation step with 08) | **proved**, standard axioms only |
| `QS.RankOneCircle.proof` | **proved except for the open proofs of 12–15**: it is `rankOneCircle_of` applied to `RankOneDisk.proof`, `TransverseKernelRigidity.proof`, `BinormalMixedRigidity.proof`, `BinormalSliceRigidity.proof`, each a whole-proof `sorry` of another lane. My files contain no `sorry`. 08 enters through `ClosedFrenetCircle.proof`, which is complete. |
| `QS.RankOneCircle_witness.proof` | not touched (separate lane, as the brief says) |

`swarm/sw lean-pressure M226 check.sh` **PASS** at `85aa33b` (Lean files unchanged since then;
[check.txt](check.txt)): 161 rows, 124 frozen hashes, no forbidden constructs, full build, 8675
declarations audited. The status line reads:

~~~
QS.RankOneCircle.proof   frozen   sorry: QS.BinormalMixedRigidity, QS.BinormalSliceRigidity, QS.RankOneDisk,
                                         QS.TransverseKernelRigidity
~~~

The comparator (`--comparator`) was not run: `lean-pressure/` has no `comparator.json`, and 16 cannot be
sorry-free while 12–15 are open.

## Files (new helpers prefixed `OneCircle`, in `lean-pressure/QS/Proofs/`; test in `QS/Tests/`)

| file | content |
|---|---|
| `OneCircleSimilar.lean` | Frenet data of `η l = λ⁻¹ • σ • γ(λ l)`, `λ > 0`, `σ = ±1`: `η' = σ γ'(λ·)`, curvature `λ k(λ·)`, normal `σ N(λ·)`, binormal unchanged, torsion `σ λ τ(λ·)`. All identities hold without differentiability (unconditional `deriv_comp_mul_left`, `deriv_fun_const_smul_field`). `HasConstantFrenetData`, `IsClosedCurve` and ranges transfer. |
| `OneCircleAxis.lean` | openness of the disk; `deriv d.axis l = d.Xl (l, 0)`; on the axis `B_new (γ l) = q(0) • γ' l` (velocity at `z = 0`, `∇H(0) = 0`, strength one); `q(0) > 0`; units: `original c ε ∘ spatial c ε = id` and `B (original c ε y) = (ε b₀) • field c ε B y` for `ε = ±1`. |
| `OneCircleAssembly.lean` | `physical_circle`: from `Covers … ε c d`, `ε = ±1` and constant normalized `(κ₀, τ₀)`, `τ₀ = 0` and the whole conclusion of 16 with `κ = c.d κ₀`, `η l = c.d⁻¹ • ε • d.axis (c.d l)`, `P = 2πg / c.d`. |
| `OneCircleBranch.lean` | rows of `HasRows` → `d.data.ConstantOn univ`, one theorem per branch, each with only its own antecedent as hypothesis. |
| `OneCircleMain.lean` | `circle_of_cover`, `rankOneCircle_of`. |
| `RankOneCircle.lean` | the public proof. |
| `QS/Tests/OneCircleWitness.lean` | the proof applied to the witness assumptions (below). |

## Route

As X157/result steps 1–4 and X177/result §16.

1. **12, first conjunct** on `fill, core, sig` gives units `c`, a disk `d`, `Covers … ε c d` and `d.HasRows`.
2. **Constancy** of the normalized curvature and torsion, `d.data.ConstantOn univ`
   (`d.data.k = Frenet.curvature d.axis`, `d.data.τ = Frenet.torsion d.axis` by definition), by the branch
   `HasRows.branch : InV ∨ InL` and the sign of `e` (details of each use below).
3. **Physical curve.** `η l = S⁻¹ γ(c.d l) = c.d⁻¹ • ε • γ(c.d l)` with `γ = d.axis`. By `OneCircleSimilar`
   it is closed of period `2πg/c.d`, unit speed, with curvature `c.d κ₀` and torsion `ε c.d τ₀`;
   its range is `S⁻¹(S Γ) = Γ` by `Covers.core`.
4. **08, first conjunct, applied to `η` itself** (one of the two routes X177 §16 allows): torsion
   `ε c.d τ₀ = 0`, so `τ₀ = 0`, and `Γ = range η` is the whole circle of radius `(c.d κ₀)⁻¹`. The Frenet data
   of `η` are then `(P, c.d κ₀, 0)`.
5. **Direction `B/|B|` in both orientations.** On the normalized axis `B_new(γ l) = q(0) γ'(l)` with
   `q(0) > 0`. The normalized field is `ε b₀⁻¹ B(S⁻¹ ·)`, so `B(η l) = ε b₀ q(0) γ'(c.d l) = b₀ q(0) η'(l)`:
   the two factors `ε` (one from the field, one from `η' = ε γ'`) cancel, and `b₀ q(0) > 0`. With `|η'| = 1`,
   `η' = B/|B|`. For `ε = -1` the principal normal flips, the binormal `T × N` does not, and the torsion
   changes sign, which is harmless since it is zero.

## Use of each open antecedent (all are frozen statements; their proofs are `sorry` in other lanes)

| antecedent | part used | arguments | where |
|---|---|---|---|
| 12 `RankOneDisk` | first conjunct only (the free identities are unused) | `fill, core, sig` of 16 | `rankOneCircle_of` |
| 13 `TransverseKernelRigidity` | all | `d.data`, `L = d.period = 2πg`, `InV`, `HasRows.regular/periodic/riccati`, `TransverseRowsOn univ` = rows `R₂₀, R₃₂, R₃₀, R₄₃, R₄₂, R₄₀` from `HasRows.rows` | `constantOn_of_V` (branch V) |
| 14 `BinormalMixedRigidity` | all | `d.data`, `J = univ` (nonempty, preconnected), `InL`, `e ≠ 0`, `regular`, `riccati`, `MixedRowsOn univ` = `R₂₀, R₂₁, R₃₀, R₃₁, R₃₂, R₄₂, R₄₃` | `constantOn_of_mixed` (branch L, `e ≠ 0`) |
| 15 `BinormalSliceRigidity` | second conjunct only (drift and travelling wave unused) | `fill, core, sig, c, d, Covers, HasRows, InL, e = 0` | `constantOn_of_rows` (branch L, `e = 0`) |
| 08 `ClosedFrenetCircle` (proved) | first conjunct only | `HasConstantFrenetData η (2πg/c.d) (c.d κ₀) (ε c.d τ₀)` | `physical_circle` |

Each branch theorem in `OneCircleBranch.lean` takes only its own antecedent, so a partial completion of
12–15 gives the corresponding branch of 16 without the others.

## Tests (`QS/Tests/OneCircleWitness.lean`)

* `unit_circle`: from `UnitControl Ψ n p₀ d` (both `VerticalControl`, kernel V, and `RadialControl`,
  kernel L, sign `+1`) the circle **without any open antecedent**: the control carries its own disk with
  `Covers … 1 ⟨1, 1⟩ d` and `k = 1, τ = 0`, so `physical_circle` alone returns `IsAxisCircle Γ o e 1`, a
  closed `η` along `B/|B|` with `HasConstantFrenetData η P 1 0`. Radius 1 agrees with the unit circle `Γ`.
* `doubled_circle`: from `DoubledControl Ψ p₀` (sign `−1`, field `−2B(−u/2)`, `F₀ = A₀ = 4`, `Ψ₀ = 0`),
  given 16, the full conclusion on the doubled axis `(−2)•Γ` along the reflected field.
* all four controls of `RankOneCircle_witness` at any `p₀`, with 12–15 as parameters through
  `rankOneCircle_of`, and once more through `RankOneCircle.proof`.

## Where the route departs from the source

* 08 is applied once, to the physical curve, rather than to the normalized axis followed by undoing the
  similarity; X177 §16 allows both. This needs the torsion of the similar curve (`torsion_similar`) but no
  transport of the circle.
* The orientation is checked through the field on the axis (`IsStrengthDisk.velocity` at `z = 0`), not
  through the generator `K`.

## What I noticed

* **Hypotheses not needed by the assembly.** Given constancy, the physical step uses only `Covers`
  (`strength_pos`, `length_pos`, `core` and, from `disk`: `closed_axis`, `smooth_axis`, `unit_speed`,
  `velocity`, `critical`, `speed_pos`, `radius_pos`, `smooth`) and `sig.sign`. `Covers.action`, `generator`,
  `primitive`, `multiplier`, `speed` and `strength` are not used, and `fill`, `core`, `sig` only feed 12 and 15.
  `Covers` itself does not force `ε = ±1`; 16 takes that from `HasPrimitiveSignature.sign`.
* **Stronger conclusion.** `circle_of_cover` also gives: the normalized axis has zero torsion, the physical
  curvature is `c.d κ₀`, the period is `2πg/c.d`, and the curve is explicit, `η = S⁻¹ ∘ γ(c.d ·)`.
* **Reusable lemmas.** `OneCircleSimilar` (Frenet data under `λ⁻¹ σ γ(λ ·)`, all unconditional) and
  `OneCircleAxis.field_axis` / `field_original` (axis direction and units of any `IsStrengthDisk`/`Covers`).
* **Possible follow-up for the witness lane.** The doubled control's normalized objects coincide with the
  unit control's under `c = ⟨2, 1/2⟩`, `ε = −1` (`spatial '' (−2 W) = W`, `field = B`, `pressure = p₀ − Ψ`).
  A transport of `Covers` along this similarity would give the doubled circle of radius 2 from
  `physical_circle` without 12–15.
* **Check under the 4 GB cap.** The first full `check.sh` was killed for memory (exit 137) in
  `QS.Lib.PressureQuarticStagePuL` (another lane's module) when compiled beside other modules; built alone,
  it fits (26 s). `MEMORY: check.sh full build, PressureQuarticStagePuL in parallel > 4 GB share`.

No proposed changes to frozen statements.
