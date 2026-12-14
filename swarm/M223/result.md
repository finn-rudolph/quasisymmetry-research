Last updated 2026-12-14 13:56 by lane M223 (Claude Opus 5.5)

# M223 result: witness of companion 31, `QS.MagneticTimeAnalytic_witness.proof`

No GAP.

## 1. Status

**`QS.MagneticTimeAnalytic_witness.proof` (`lean-pressure/QS/Proofs/MagneticTimeAnalytic_witness.lean`):
proved.** There is no `sorry` and no named open lemma. `swarm/sw lean-pressure M223 check.sh` passes on the last
commit (21ca66b) and reports `QS.MagneticTimeAnalytic_witness.proof  frozen  proved`. The axiom audit allows only
`propext`, `Quot.sound` and `Classical.choice`.

The witness keeps its full generality: arbitrary smooth profiles `f, g`, an arbitrary constant `p₀`, all of `ℝ³`,
all times, and the first spatial variation in the direction `(0, 1, 0)`. No frozen file, no previous proof, and no
other lane's file was edited. The main theorem `QS.MagneticTimeAnalytic.proof` is untouched and still `proved`.

## 2. The route

Everything is direct coordinate calculus. It reuses the public helpers of `QS/Proofs/FillingExampleCalculus.lean`
(`lin3`, `d3_*`, `curl_vec3`, `divergence_vec3`, `gradient_of_lin3`, `hasDerivAt_vec3`, `fderiv_apply_coord`),
which are imported and not changed. That file is a proof file of lane M192, so the witness depends on it. No new
`QS/Lib/MagneticShear*` module was needed. The helpers are short and stay in the proof file under the namespace
`QS.MagneticShear`.

* `isScalarMHD`:
  * the field and the pressure are smooth (`contDiff_piLp`);
  * `div B = 0`;
  * `curl B = (g', 0, -f')`;
  * `∇p = (0, -(f f' + g g'), 0) = curl B × B`.
* `trajectory`: `t ↦ Φₜ(x)` has derivative `(f(y), 0, g(y)) = B(Φₜ(x))` for every `t`, through
  `IsIntegralCurve.isIntegralCurveOn`.
* `isLocalMagneticFlow`:
  * `D = Set.univ` and `magneticTimes univ x = univ`;
  * `uncurry Φ` is smooth;
  * `Φ₀ = id`;
  * the composition law `Φ_{t+s} = Φ_t ∘ Φ_s` holds by `ring`.
* `fderiv_shear`: `DΦₜ(x)(0, 1, 0) = (t f'(y), 1, t g'(y))`, from the explicit `HasFDerivAt` of each component.

**Additions (public theorems, beyond the frozen statement).** The brief asks to keep both pressure examples of
`statements/MagneticTimeAnalytic.md`, so the proof file also proves the following:

* `QS.MagneticShear.linear_example`: `(f, g) = (y, 1)`. It gives a scalar MHD equilibrium and a flow, and:
  * the pressure varies: `p(0,0,0) ≠ p(0,1,0)`;
  * the first variation is `(t, 1, 0)`;
  * the first variation is injective in `t`.
* `QS.MagneticShear.helical_example`: `(f, g) = (cos y, sin y)`. It gives the same equilibrium and flow properties,
  and:
  * the pressure is constant: `p ≡ p₀ - 1/2`;
  * the first variation is `(-t sin y, 1, t cos y)`;
  * the first variation is injective in `t`.

Both are derived from the general lemmas. "Nonconstant first variation in time" is stated in the stronger form:
distinct times give distinct values.

## 3. Where the route departs from the source

Nowhere. The English witness is a direct computation, and the Lean proof follows it.

## 4. Proposed changes to frozen statements

None. The frozen witness is true as stated.

## 5. Noticed

* The witness needs only `f, g` differentiable for the trajectory, flow law and variation parts. Smoothness
  (`ContDiff ℝ ∞`) is needed only for `field_smooth`, `pressure_smooth` and the flow's `smooth` field. The
  trajectory conjunct does not use the hypotheses at all.
* **Build memory.** The first full `check.sh` failed under the 4 GB cap. `QS.Lib.PressureQuarticStagePvL` and
  `QS.Lib.PressureQuarticStagePuL` (another lane's files) were compiled side by side and killed (exit 137). Built one
  at a time, each fits (19 s and 26 s), and the check then passed. This affects any lane with a 4 GB share that runs
  the check on a cold build. MEMORY: `check.sh` cold build, more than 4 GB with 2 threads.
* The deprecation warnings in `QS/Lib/MagneticTime*` (M210) are harmless.
