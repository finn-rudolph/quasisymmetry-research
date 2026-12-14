# M239 result · 43 (force-free profile) and 44 (assembly)

**No GAP.** No frozen statement looks false or mis-stated. No open lemma of this lane remains.

## Per statement

| Statement | Status | Remaining dependencies |
|---|---|---|
| 43 `QS.ForceFreeProfile.proof` | **proved from 41.** Its proof is `ForceFreeProfile_of_angularRigidity AngularRigidity.proof`. | only `QS.AngularRigidity.proof` (a `sorry` stub on this branch; lane M237) |
| 44 `QS.PressureRigidity.proof` | **proved from 41–43.** Its proof is `PressureRigidity_of AngularRigidity.proof PreferredHelicity.proof ForceFreeProfile.proof`. | `QS.AngularRigidity.proof`, `QS.PreferredHelicity.proof` (stubs) |

The implications are sorry-free, checked with `#print axioms` (`propext`, `Classical.choice`, `Quot.sound` only):

- `QS.ProfileForceFree.of_rotation` : `IsAngularFilling U Γ B p s I → ‖e‖ = 1 → IsRotationSymmetry U Γ B s I o e →
  ForceFreeProfileOn U Γ B s I`.
- `QS.ProfileForceFree.ForceFreeProfile_of_angularRigidity : AngularRigidity → ForceFreeProfile`.
- `QS.PressureRigidity_of : AngularRigidity → PreferredHelicity → ForceFreeProfile → PressureRigidity`.

So once 41 and 42 are proved, 43 and 44 need nothing more.

## Dependency of 43 on 41 and circularity

43 uses only the **conclusion** of 41: `IsRotationSymmetry U Γ B s I o e` and `‖e‖ = 1` (the first conjunct of
`IsAxisCircle`). It does not use the center, the radius or the circle shape of Γ. It uses no resonance result, in particular not 32
`ResonantAzimuthal` (curl B = 0 on a resonant band). Zero-speed bands and their boundaries are handled inside the
proof (step 4): `inner_curl_self_eq_zero` shows ⟨curl B, B⟩ = 0 directly wherever B ∥ K on an open set, which is all
that is needed. This matches the edge 41 → 43 of `lean-pressure/DEPENDENCIES.md`.
`QS/Proofs/ForceFreeProfile.lean` imports `QS.Proofs.AngularRigidity`. The helpers `ProfileForceFree*` import no
proof of 41–44. Lean's import graph rules out a cycle. I checked branch M237 (925ccba): its `AngularRigidity.lean` and
everything it imports never import a 43 or 44 file.

## Route (`lean-pressure/QS/Proofs/ProfileForceFree*.lean`)

Let `V = U \ Γ`, `K(x) = e × (x − o)`, and `m = ⟨curl B, B⟩/|B|²` (`mult`).

1. Since `B ≠ 0`, every μ with curl B = μB on U equals m on U. m is C^∞ on U (`mult_eq`, `contDiffOn_mult`). The
   multiplier stays arbitrary: no regularity of μ is assumed.
2. `div curl B = 0` (`QS.Lib.Vector3`) and `div(mB) = dm(B)` give `dm(B) = 0` on U (`fderiv_mult_field`).
3. Rotation: B∘T_v = Q_v∘B on the open U. By the chain rule `dB(T_v x)∘Q_v = Q_v∘dB(x)`. The curl is the antisymmetric
   part of dB, and Q_v preserves ⟨,⟩ and × (`inner_rotateVector`, `rotateVector_cross`, coordinate certificates via
   `linear_combination`). Hence `⟨curl B(T_v x), Q_v c⟩ = ⟨curl B(x), c⟩` (`inner_curl_rotate`) and
   `m(T_v x) = m(x)` (`mult_rotate`). Differentiating at v = 0 gives `dm(K) = 0` (`fderiv_generator_eq_zero`). The
   leaves are invariant, so s∘T_v = s on V and `ds(K) = 0`. `ds(B) = 0` is the label's tangency.
4. Pointwise dichotomy, not a leafwise one (`cross_gradient_eq_zero`). Where B × K ≠ 0, ∇m and ∇s are both ⊥ B, K,
   hence parallel. On any open set where B × K = 0 and K ≠ 0 we have ⟨B, e⟩ = ⟨B, x − o⟩ = 0. Differentiating these
   and using the curl identity gives ⟨curl B, K⟩ = 0, so m = 0 there (`inner_curl_self_eq_zero`). If
   ∇m × ∇s ≠ 0 at some point, it is ≠ 0 on an open W. Then B × K = 0 on W, and on W minus the rotation line m = 0, so
   ∇m = 0 at such a point: a contradiction. This covers resonant bands, their boundaries, isolated resonant leaves
   and points of V on the rotation line.
5. On each level the joint chart X of `angular` (C¹, range = level) gives d(m∘X) = ⟨∇m, dX·⟩ = k⟨∇s, dX·⟩ = 0, so
   m is constant on the level (`eq_on_chart`, `is_const_of_fderiv_eq_zero`).
6. `L t = m(invFunOn s V t)`. L is C^∞ at each t₀ = s(x₀) by the C^∞ inverse function theorem for
   τ ↦ s(x₀ + τ∇s(x₀)) (`contDiffOn_profile`). Smoothness is asserted on I = s(V) only, as stated.

**Departures from the source** (X162/force_free, X164/audit §4). The source argues per leaf: "B and K span the
nonzero-speed leaves, λ = 0 on open zero-speed intervals, continuity covers the remaining leaves". That needs K to be the
Boozer symmetry field (constant in the joint chart), so that independence of B and K is uniform on a leaf. This is
internal to 41's proof, not part of its statement. The pointwise version in step 4 needs only the statement of 41. It
shows m = 0 on every open set where B ∥ K, not only on unions of leaves. Leaf connectedness comes from the chart, not
from the `connected` field.

## What I noticed

- **Hypotheses not used by 43** (given the rotation): force balance, the pressure, the primitive phase and nonconstant
  strength, the Boozer coefficients, immersion and fibres of the chart, compactness and connectedness of levels,
  `enclosed`, `shrinking`, the solid-torus chart, the axis being a field line, openness and connectedness of I, and
  the center and radius of the circle. 43 is therefore a statement about any divergence-free nonvanishing smooth field
  with a rotation symmetry about a line, tangent to the levels of a regular rotation-invariant label whose levels are
  C¹-parametrized by ℝ².
- **Stronger conclusions available.** m is C^∞ on all of U (also across Γ). L can be taken as m∘invFunOn. m = 0 on
  every open set where B is parallel to the rotation field.
- **Reusable lemmas.** `contDiffOn_profile` (a smooth function constant on the levels of a regular smooth real
  function factors smoothly through it). `inner_curl_rotate` (rotation covariance of the curl for any equivariant
  C¹ field). `inner_rotateVector`, `rotateVector_cross`, `rotL`, `hasFDerivAt_rotatePoint`,
  `fderiv_generator_eq_zero`. `cross_eq_zero_of_perp`, `eq_smul_of_cross_eq_zero`.
- 44 is the conjunction as reviewed (X171 REVIEW). `PressureRigidity_of` takes o, e, r from 41 once and applies 42 to
  that same circle and rotation. The axis clause, the rotation clause and the helicity clause therefore share o, e, r.

## Check

`swarm/sw lean-pressure M239 check.sh` gave **PASS** on the committed Lean files (da85ff8): 0 forbidden hits, build exit 0,
axioms allowed. The status table has `QS.ForceFreeProfile.proof   sorry: QS.AngularRigidity` and
`QS.PressureRigidity.proof   sorry: QS.AngularRigidity, QS.PreferredHelicity`. These are exactly the stubs of 41 and
42. Each new file re-elaborates without warnings. No `set_option maxHeartbeats`. The largest file builds in about 25 s.

## Files

New: `QS/Proofs/ProfileForceFreeRotation.lean`, `ProfileForceFreeCurl.lean`, `ProfileForceFreeLeaf.lean`,
`ProfileForceFreeAssembly.lean`. Replaced stubs: `QS/Proofs/ForceFreeProfile.lean`, `QS/Proofs/PressureRigidity.lean`.
No frozen file, witness, 41/42 proof or X186 file is touched. No register row is needed: no file was added to Defs,
Statements or Data.
