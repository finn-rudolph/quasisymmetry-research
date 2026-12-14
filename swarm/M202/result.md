# M202 result · The angular action on a regular interval (companion 02)

**No GAP.** No proposed change to frozen statements.

## Status (`swarm/sw lean-pressure M202 check.sh`: PASS, exit 0, on commit 2f43f54)

| statement | status |
|---|---|
| `QS.RegularAngularAction.proof` (`QS/Proofs/RegularAngularAction.lean`) | **proved**, no `sorry` |

The status table reports `QS.RegularAngularAction.proof frozen proved`. `#print axioms` gives
`propext`, `Classical.choice`, `Quot.sound`. Check details: 83 register rows, 65 frozen, all hashes
match. There are no forbidden constructs. The build exits 0, and none of the 25 `sorry` declarations is in an M202 file.
The axiom audit covers 2757 declarations and finds only the allowed axioms.

**Dependencies.** 01 enters only through its frozen statement, as `QS.JointBoozerAtlas.proof`.
01 is now proved (M198 closed `flow_smooth`), so 02 depends on no unfinished lemma. I opened no new
step: there is no named `sorry` lemma. I also use, without changing them, these M196 lemmas: `actionVector_change`,
`angular_description_transfer`, `sign_const_of_family`, `contDiffOn_orbit`, `chart_fderiv`,
`chart_det_ne_zero`, `contDiffAt_rowB/C`, the frame identities and `eq_of_int_valued`. I also use
the M194 vector calculus in `QS/Lib/Vector3.lean`. No frozen file changed. The proof of 01 is unchanged.

## Construction (modules `lean-pressure/QS/Proofs/RegularAction*.lean`, namespace `QS.RegularAction`)

1. **Choices** (`RegularActionMain.exists_action`). On every leaf `S_t` I choose one primitive
   representation `(X_t, M_t, N_t)`. For every `x ∈ V` I choose base angles `U x` with
   `X_{s x}(U x) = x`. The unsigned profiles `(A₀, a₀)(t)` are the two Boozer values of `(N_t, M_t)`
   in `X_t`, and they are never both zero.
2. **Local smoothness up to sign.** Near each `t`, 01 gives a smooth family `Y` on a band interval
   `D`, and its fixed pair `(M', N')`. The Boozer values of `(N', M')` in `Y_r` are smooth in `r`
   (`contDiffAt_rowB/C`). By `actionVector_change` they equal `±(A₀, a₀)(r)` (`val_change`).
3. **Global sign** (`RegularActionSign.exists_smooth_sign`). The square `z = (A₀ + i a₀)²` does not see
   the sign, so it is continuous and nowhere zero on `I`. An open interval is convex, hence
   contractible, hence simply connected. Mathlib's `Complex.exists_continuousOn_pow_eq` then gives a
   continuous square root `f = ε (A₀ + i a₀)`. Near each point, `f` is a constant sign times the smooth
   local choice, because a continuous `±1` ratio on a small interval is constant. So
   `A = ε A₀` and `a = ε a₀` are smooth on all of `I`.
4. **Data** (`RegularActionLeaf`).
   * `k_t = ε_t (N_t, M_t)`.
   * The generator is `K = W(A(s), a(s)) = |B|⁻²(A(s) B + a(s) ∇s × B)`, M196's frame field.
   * The action is `Φ_v x = X_t(U x + v k_t)`, and the identity off `V`.
   * `Ψ = ψ ∘ s` with `ψ(t) = ∫_{t₀}^t a` (`exists_antideriv`).
5. **Conditions.**
   * Group law, `Φ_v '' V = V` and invariance of `s` and `|B|` follow directly in the chart.
   * Freeness with exact period `2π`: the chart fibers and Bezout for the coprime pair
     (`sameAngle_pair_iff`).
   * Velocity: `DX_t(u) k_t = W(A, a)`.
   * `orbit`: `angular_description_transfer` from the chosen representation.
   * `orientation`: `sign_const_of_family`, using continuity of `K`.
   * Smoothness of `(v, x) ↦ Φ_v x` (`RegularActionSmooth`): on each local family the action is
     the straight translation with one `k`, so `contDiffOn_orbit` applies on `ℝ × (V ∩ s⁻¹D)`.
   * `RegularActionCalc` proves the following.
     * `DΦ_v B = B ∘ Φ_v`: `B = DX_t(u) w` with constant `w`, together with `Φ_v ∘ X_t = X_t ∘ (· + v k)`.
     * `det DΦ_v = 1`: triple products. `DX(1,0) × DX(0,1) = Δ/|B|² ∇s` with constant `Δ ≠ 0`, and
       `∇s(Φ_v x) · DΦ_v ∇s(x) = |∇s(x)|²` because `s ∘ Φ_v = s`. `RegularActionAlgebra.triple_map`
       identifies `det` with the triple product via `Module.Basis.det_comp`.
     * `Ks = KF = 0`: an invariant function has zero derivative along the velocity.
     * `[K, B] = 0`: differentiate `DΦ_v B = B ∘ Φ_v` at `v = 0`, using the symmetric second
       derivative of `(v, x) ↦ Φ_v x`.
     * `div K = 0`: the product rules, `div B = 0` and `div(∇s × B) = -∇s · curl B`.
     * `∇s · curl B = 0`: by Binet–Cauchy, `|B|² ∇s·J = (J × B)·(∇s × B) = ∇p·(∇s × B)`, and this is 0
       because `p` is constant on the leaves (`inner_gradient_curl`). No division by `∇p`, `A` or
       `a` occurs.
   * The profile identities are M196's frame identities. `∇Ψ = ψ'(s)∇s = a(s)∇s = B × K`.
6. **Reversal** (`RegularActionReverse.IsRegularAngularAction.reverse`). This is formal and field by
   field: `ε ↦ -ε`, `ψ ↦ C - ψ`, `fderiv_neg`, `lieBracket` and `divergence` of `-K`.

The checks the brief asks for:

* **Global sign:** step 3.
* **Regular interval:** `I` open and order-connected. It is used for simple connectivity in step 3,
  for the antiderivative in step 4, and for `IsBandInterval` subintervals.
* **Zero-speed and zero-pairing cases:** no step divides by `A` or `a`, and `no_common_zero` holds
  via immersion of the chart.
* **Inputs of 03 and 04:** the new test `QS/Tests/RegularActionInterfaces.lean` applies
  `QS.RegularAngularAction.proof` to the punctured band of an angular filling. It feeds both the
  action and its reversal (`C = 0`) to the regular part of 03 (`AngularDefect`), and the action to 04
  (`CoreActionExtension`). Both statements take `IsRegularAngularAction` exactly as 02 returns it.

## Where the route departs from the source

* X162 §1 says "choose one sign throughout". Gluing the local signs over `I` is a real step, as
  X172 already noted. I do it with the continuous square root above instead of a covering or
  supremum argument.
* `div K = 0`. Source: "the leaf density `b ∧ c/F` is invariant". I prove the infinitesimal
  statement directly from the explicit formula for `K`. The only physics input is `∇s · curl B = 0`,
  proved by Binet–Cauchy from force balance and leafwise constancy of `p`, for any `∇p`.
* `det DΦ_v = 1` is the finite form of the same invariance, via triple products in one chart. There
  is no Liouville formula, which Mathlib lacks.
* `[K, B] = 0`. Source: "`Y` is a constant vector in period angles". I differentiate the proved
  finite law `DΦ_v B = B ∘ Φ_v` with the symmetry of second derivatives instead of pushing forward
  coordinate brackets.
* The action is defined directly by chart translation, not as the flow of `K`. Its smoothness comes
  from the local families of 01, so no ODE theory beyond 01 is needed.

## Noticed

* The connectedness of the leaves (`IsRegularLabel.connected`) is used neither by 01 nor by 02. It
  follows from the joint charts anyway, because each leaf is the range of a continuous map on `ℝ²`.
* Smoothness of the action is not needed for `Ks = KF = 0` or for `div K = 0`; the velocity is
  enough. `DΦ_v B = B ∘ Φ_v` and `det DΦ_v = 1` need only differentiability of `Φ_v`. `[K, B] = 0`
  needs `C²` jointly.
* `div B = 0` and force balance are used only for `div K = 0`. Leafwise constancy of `p` is used only
  for `∇s · curl B = 0`.
* Lemmas worth reusing:
  * `exists_smooth_sign`: pairs that are locally smooth up to sign and nowhere `(0,0)` on an open
    interval have a smooth global sign. This is a reusable gluing tool.
  * `IsRegularAngularAction.reverse`: needed by 05 for its choice of orientation (`ε` in
    `CoreActionExtension`).
  * `triple_map`, which gives `det L` via triple products.
  * `inner_cross_cross` (Binet–Cauchy) and `cross_frameField_frameField`.
  * `inner_gradient_curl`: the current is tangent to the leaves on any regular band, including
    pressure plateaus.
  * `exists_antideriv`, and `gradient_comp_label` for the gradient of a function of the label.
  * `fderiv_slice_snd` and `hasDerivAt_slice_fst` for partial derivatives of `(v, x) ↦ Φ_v x`.
  * `Setting.fderiv_gen_eq_zero`: an invariant function is annihilated by `K`.
* For the separate witness lane of 02: `Setting.orbit`, through `angular_description_transfer`,
  reduces the `orbit` clause to one chart per leaf. `orientation` then follows from `orbit` and
  continuity of `K`, as `Setting.orientation` shows.

## Files (all new except the proof stub)

`lean-pressure/QS/Proofs/RegularAction{Reverse,Sign,Leaf,Smooth,Algebra,Calc,Main}.lean` (1295
lines), the proof `lean-pressure/QS/Proofs/RegularAngularAction.lean` (previously `:= sorry`), and
the test `lean-pressure/QS/Tests/RegularActionInterfaces.lean`. None contains `axiom`, `sorry`,
`set_option` or a local instance. No register row is needed because no file is in `QS/Defs`,
`QS/Statements` or `QS/Data`.
