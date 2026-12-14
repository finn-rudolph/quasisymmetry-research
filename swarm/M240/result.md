# M240 result · 32 `QS.ResonantAzimuthal`

**No GAP.** Every formalized step agrees with S6 648–730 and Q5 §§3a–b; I found no mathematical issue.

## Statement

**32 `QS.ResonantAzimuthal.proof`** (`lean-pressure/QS/Proofs/ResonantAzimuthal.lean`): **proved except for one
named `sorry` lemma**, `QS.ResonantBand.frenet_moment` (`QS/Proofs/ResonantBandFrenet.lean`). The frozen statement is
unchanged; `check.sh` passes (last section).

### The open lemma `frenet_moment`

```lean
theorem frenet_moment : ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a →
          ∀ D : Set ℝ, IsBandInterval I D → (∀ t ∈ D, a t = 0) →
            ∀ x ∈ V, s x ∈ D →
              frenetRate (unitField B) (logStrength B) x = 0 ∧
                2 * frenetTorsion (unitField B) (logStrength B) x = frenetTwist (unitField B) x := sorry
```

With `T = B/|B|`, `f = log|B|` (`logStrength B = ½ log F`), `κ = ∇f = kN`, `L = T × N`:
`frenetRate T f = ⟨κ, ∇_T κ⟩/k² = k'/k = x`, `frenetTorsion T f = ⟨∇_T κ, L⟩/k = τ` (the Frenet torsion of the
field lines, `N' = -kT + τL`), and `frenetTwist T = curl T · T = λ`. So the lemma is exactly S6's conclusion
“Thus `x = y = 0` everywhere” (`y = τ - λ/2`) of the moment argument.

**Why it is open.** It is the moment argument itself, S6 690–712 (Q5 §3b ACCEPTED, `review/moments.md`). It needs:
- the bracket identities of S6 671–689 for `V = kL`, `W = N/k`: `[T,V] = 0`, `[T,W] = -T + (2y/b)V`,
  `[V,W] = λT + dV`, and `V log k`, `Vτ`, `Wk`;
- the zero integral `∮ y/b dl = 0` (S6 692–698): pull back `W` over one period of `Y = e^{-f}T`, using that the
  return map of the action is the identity together with its differential;
- the Jacobi identity `d' = V(2y/b)`, the identities `Vλ = 4E'` and `DE = S'` with `D = V + λT`, and
  `Tλ = 0` and `[T,V] = 0` to make `Vλ` and `DE` constant along each closed orbit, hence `E' = S' = 0`;
- the endgame on each closed field line (S6 706–712): on `x² + y² > 0`, `x' = -b/4 + Hy`, `y' = -Hx`,
  `(bH)' = 0`; zeros are isolated and the constant carries across them; integrating `x'` gives
  `0 = -¼∮b + c∮y/b < 0`.
None of these pieces is formalized. The commuting binormal variation `V`, integration over field-line periods, and
the zero-set analysis on the circle are each substantial.

**What is already available to it** (all proved, all on the band over `D`): `dp = 0`; `A ≡ c ≠ 0`; `F K = c B`;
`B·∇F = 0`; `∇F ≠ 0` (`k > 0`); `FrenetHyp` for `T, f`, namely `|T| = 1`, `div T = 0`, `∇_T T = ∇f ⊥ T`, `∇f ≠ 0`
(`frenetHyp_band`); `J = λB` and `Bλ = 0` (`curl_eq_twistB_smul`, `fderiv_twistB_field`); `λ = curl T · T`
(`frenetTwist_eq`); and the closed unit-speed field line `γ(u) = Φ(μu) x₀`, `μ = |B(x₀)|/c`, of period `2π/|μ|`
(inside `closure_of_moment`).

**How it is used** (all proved):
1. `closure_of_moment` (`ResonantBandClosure.lean`): along `γ`, `x = 0` makes `k` constant, and `2τ = λ` with
   `Bλ = 0` makes `τ` constant. 08 `ClosedFrenetCircle.proof` then gives `τ = 0`, hence `λ = 0`
   (S6 713–714, Q5 §3b).
2. `frenet_scalars_eq_zero`: `x = τ = λ = 0` on the band over `D`.
3. `FrenetHyp.toFrameHyp` (`ResonantBandTwist.lean`): the transverse block of `DT` in the frame `N, L` is
   `(-x, -τ; λ-τ, x)` (S6 676–678, `review/moments.md`), so `T` has no transverse derivative and
   `DT(w) = ⟨T,w⟩∇f`.
4. `FrameHyp.rigid` (`ResonantBandFrame.lean`): the Hessian of `f` is `Dκ(u) = ⟨κ,u⟩κ - k²⟨T,u⟩T`. So `L` has
   zero derivative, the centres `X + κ/k²` move only along `L`, and `e^{2f}/k²` has zero derivative
   (S6 719–724).
5. `frame_rigid`, `local_rotation` (`ResonantBandLocal.lean`): near each point,
   `K = (c/(2|B|³/|∇F|)) L × (X - o)`, a multiple of one rotation field.
6. `exists_rotationField_of_local` (`ResonantBandGlue.lean`): one `(o, e)` on the whole band over `D`.
7. Assembly (`ResonantAzimuthal.lean`).

### The conclusions, checked separately

- **Nonzero constant:** `pairing_eq_const`. `A' = 0` on `D` by 03 `zero_speed` and the submersion `s`, so `A ≡ c`
  on the interval `D`, and `c ≠ 0` by `no_common_zero` since `a = 0`.
- **One fixed line, unit speed, sign:** `exists_rotationField_of_local` gives `K = e × (x - o)` on the whole band
  over `D`. Then `flow_eq_rotatePoint` shows that `Φ_v` is the rotation by `|e|v` about `e/|e|`, and
  `norm_eq_one_of_free` (stabilizer exactly `2πℤ`) gives `|e| = 1`. The sign is that of `K`, so
  `MatchesRotationOn V s D K o e` holds with 32's conventions.
- **Leaves:** `image_leaf_eq`: each rotation `rotatePoint o e v` maps each leaf onto itself.
- **Field direction:** `field_eq_azimuthal`: `B = (c/|R|²) R` with `R = e × (x - o) = K ≠ 0`.
- **Current:** `curl_azimuthal` (coordinates) with `curl_congr`: `curl B = 0` on the band over `D`.
- **Pressure:** `fderiv_pressure_eq_zero`, from 03 `zero_speed`.

## Modules (all new, `lean-pressure/QS/Proofs/`, sorry-free except `ResonantBandFrenet.lean`)

| module | content |
|---|---|
| `ResonantBandPairing` | `dp = 0`, `A' = 0` (03); `A ≡ c ≠ 0`; `F K = A B` |
| `ResonantBandCurl` | `curl_congr`, `curl_azimuthal` |
| `ResonantBandFlow` | `crossCLM`, `flow_eq_rotatePoint`, `norm_eq_one_of_free`, `image_leaf_eq` |
| `ResonantBandGlue` | `rotationField_eq_of_eventuallyEq`, `image_mem_nhds_of_gradient_ne_zero`, `exists_rotationField_of_local` |
| `ResonantBandField` | `field_eq_azimuthal` |
| `ResonantBandCurvature` | `strengthGrad_ne_zero` (`k > 0`) |
| `ResonantBandFrame` | `FrameHyp`, the Hessian of `f`, `FrameHyp.rigid` (direct finish) |
| `ResonantBandTwist` | `FrenetHyp`, `sum_apply_single_eq_frame` (trace in a frame), `fderiv_T_eq_zero`, `toFrameHyp` |
| `ResonantBandFrenet` | `unitField`, `logStrength`, `DB(B) = ∇F/2`, `∇_T T = ∇f`, `div T = 0`, `frenetHyp_band`, **`frenet_moment` (open)** |
| `ResonantBandClosure` | `J = λB`, `Bλ = 0`, `λ = curl T·T`, `closure_of_moment` (via 08), `frameHyp_band` |
| `ResonantBandLocal` | `frame_rigid`, `local_rotation` |

Inputs: 03 `AngularDefect.proof` (`dp = 0`, `dA = 0`) and 08 `ClosedFrenetCircle.proof` (closure); both are proved.
Not used: 35, 40, 41 or the global dimensional conclusion. Lane M235's `PropagateFlow.lean` (for 35) has similar flow
lemmas. I restated them in `ResonantBandFlow` under my own names so that 32 does not import the proof of 35.
`FillingExampleCalculus` (lane M192) supplies the coordinate calculus for `curl_azimuthal`. No frozen module or other
lane's file was changed.

## Where the route departs from the source

1. `dp = 0` and `dA = 0` come directly from 03 `zero_speed`, not from X145 v2 and the pullback integration of
   S6 652–657.
2. `k > 0`: a critical point of `F` stays critical along the action (`F` is invariant, `det DΦ = 1`). There `dp = 0`
   gives `DB(B) = 0`, so the orbit is affine with velocity `K(x) ≠ 0`, which contradicts `Φ_{2π} x = x`. This is
   S6's “its vanishing on one orbit would make that closed orbit straight”, transported by the action instead of
   along `T`.
3. Transverse derivatives: the matrix `(-x, -τ; λ-τ, x)` comes from `⟨T, κ⟩ = 0`, symmetry of `D²f`, the curl
   identity, and a frame trace of `div T = 0`. This is the derivation in `review/moments.md`, not the bracket
   formalism.
4. Closure uses 08: a closed curve with constant curvature and torsion has zero torsion. Q5 uses the Darboux vector
   `τT + kL`. The closed field line is the action orbit reparametrized to unit speed. `Bλ = 0` comes from `div J = 0`
   and `J = λB`.
5. Direct finish: done as calculus with the Hessian of `f`, not with the frame brackets. The constant quantities are
   `L`, the centre projected perpendicular to `L`, and `e^{2f}/k²`, which is equivalent to S6's `e^f/k`.
6. Unit speed and orientation come from the exact stabilizer `2πℤ` of the free action, not from a separate
   normalization.
7. Gluing over `D` uses connected leaves (`IsRegularLabel.connected`), `D` preconnected, and `s` an open map. The
   band need not be connected.

## Proposed changes to frozen statements

None.

## What I noticed

- `HasAngularLeaves` is used only through 03 (`AngularDefect.proof`).
- The proof gives more than 32 states on the band over `D`: `K = e × (x - o)` everywhere, `∇F ≠ 0`, `J = λB` with
  `Bλ = 0`, `div(B/|B|) = 0`, and, once `frenet_moment` is closed, `λ = 0`.
- Reusable lemmas:
  - `curl_azimuthal` (any axis, off the line);
  - `flow_eq_rotatePoint` and `norm_eq_one_of_free`: a free `2π`-action generated by a rotation field has unit speed;
  - `exists_rotationField_of_local`: local-to-global gluing of an affine field over connected leaves;
  - `strengthGrad_ne_zero`;
  - `FrameHyp.rigid`: the direct finish as pure calculus;
  - `FrenetHyp.fderiv_T_eq_zero`: the transverse matrix;
  - `sum_apply_single_eq_frame`: divergence as a trace in any orthonormal frame;
  - `closure_of_moment`: closure for any band with the moment output;
  - the bilinear helpers `hasFDerivAt_cross` and `hasFDerivAt_inner'`.
- A natural next split of `frenet_moment`: (a) along each closed field line, `E' = 0`, `S' = 0` and `∮ y/b = 0`,
  which is the bracket calculus; (b) a pure ODE lemma on the circle, from (a) and `b' = 2xb`, `b > 0`, to
  `x = y = 0`, which is S6 706–712. Part (b) is self-contained real analysis. It needs `C²` data, because of
  `y'' = -Hx'` at the zeros.
- Lean notes (module system):
  - Definitions in another `Proofs` module cannot be unfolded, so I added equation lemmas (`unitField_apply`,
    `frenetRate_apply`, …). These must be proved `by rw [def]`, since `rfl` is rejected for exported theorems.
  - This Mathlib has no `HasFDerivAt.norm` with an explicit derivative; I used `sqrt ∘ ‖·‖²` instead.
  - `h.div` on `E → ℝ` resolved to the one-variable lemma; I used `mul`/`inv` instead.
  - `λ` cannot be used as an identifier.

## Check

`SW_TIMEOUT=2700 swarm/sw lean-pressure M240 check.sh` → **PASS** on 0f808d2 (Lean files as in 6596292, the last
Lean commit). Status table: `QS.ResonantAzimuthal.proof  frozen  sorry: QS.ResonantBand.frenet_moment`,
`QS.ResonantAzimuthal_witness.proof  frozen  proved`.
