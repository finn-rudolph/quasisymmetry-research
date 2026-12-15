# X197 · Meridional inputs for companion 34

**No GAP found.** No changes proposed to frozen files. The pressure project is the only Lean project changed.

## Status

* Proved `QS.ZeroJoinSetting.meridian_inputs` in [ZeroJoinMeridianInputs](../../lean-pressure/QS/Proofs/ZeroJoinMeridianInputs.lean). It takes the setting and the joining value hypothesis already used by both mode lemmas. All new proofs are complete.
* `QS.ZeroPairingJoin.proof` still depends on `QS.zeroJoin_fixed_mode` and `QS.zeroJoin_high_modes` by design. Neither proof was assigned here. `QS.ZeroPairingJoin_witness.proof` is unchanged.
* The source is [X155 §§1–2](../X155/continuation.md) with [review §§1–2](../X155/REVIEW.md), [M250's follow-ups](../M250/result.md) and [the sign correction](../M250/REVIEW.md).

## Using the result

With `h : ZeroJoinSetting …`, `hc : ∀ x ∈ leaf V s t₀, Ψ x = c`, start as follows.

```lean
obtain ⟨α, U, hα, ha, r₀, hr₀, hdata⟩ := h.meridian_inputs hc
```

Here α is the pairing as a function of the primitive. On the open collar U, `ha.actual` gives α(Ψ(x)) = A(s(x)), and the reference uses α(ψ(x)) where ψ is the rotational average of Ψ. The collar U and α are shared by every small radius and both signs. For `r ∈ Ioc 0 r₀`, `τ = 1 ∨ τ = -1`, use `hdata r hr τ hτ` to get `Meridian.Inputs`. Its fields include the following.

* `regular` gives the signed frame, its smooth coefficients, rotation equivariance and the bracket identities (4). Write `f := Meridian.reference o e Ψ α`. Its `R` is X155's D as a vector field, `pitch` is ω, `star` is B⋆ and `along W u` is Wu. The positive tangent is E × N, so T × E = N and ρ² b T = R × ∇ψ. I exposed the existing definition of `IsEquivariantAlong` in ZeroJoinFrame so downstream modules can use its defining equality. I corrected both frame comments there.
* `slabs` gives a short straight segment back to the joining level, and a ball of directions in which short segments stay in the closed slab. The direction can reverse near the far end. Both estimates hold up to the two boundary levels.
* `estimates` gives (1)–(3), with full ambient iterated derivatives. `Order D F a g` means every exponent strictly between 0 and a works, with a constant independent of the point and the sufficiently small positive width. F is the supremum of the Euclidean norm of the departure on the slab, including zero. `Rapid.small` gives F ≤ εⁿ eventually for each n, and `Rapid.mesh` gives F^δ ≤ ε/4 for each δ > 0. The latter can be used at a smaller exponent to absorb any fixed stencil length.
* `jets` gives equality of all ambient derivatives of the field and primitive with the reference on the join, and vanishing of all defect derivatives there. The reference is solenoidal throughout the collar. No force equation away from the join is imposed on it.
* `unknowns` gives order 1 up to losses for a,d,u,y,H,e = Pd,s₀ = Xu and A s₀, with H the current defect. `forcing` gives order 2 up to losses for the scalar errors in [the exact rows (5)–(6)](../../lean-pressure/QS/Proofs/ZeroJoinMeridianStrain.lean), named `Ta Tu Xd Xa PH Py Pu Xy` under `Meridian.Regular`. In particular, Xy has no Xu term. `Controlled.directional` preserves these orders and `Controlled.jets` gives arbitrary fixed derivative bounds. The proof of Xd uses zero divergence, supplied by `estimates.solenoidal`.
* `Inputs.transfer` takes three scalar mode bounds by wF to the Cartesian bound LwM for any componentwise bound M. It works uniformly for every frequency and nonnegative w, with one L for the compact collar. The identity uses yT + dN + u(R − LT), which preserves the frequency exactly.

## Proof choices

The bracket [X,T] kills ψ because Xψ = 1 and Tψ = 0. Its normal component therefore vanishes, giving Tℓ = qℓ without any divergence calculation. Differentiating ℓ b ρ = 1 gives g = −q−t. The trace in the signed frame then gives the solenoidal reference.

I used the local inverse of the radial primitive, whose derivative at the join is nonzero. Reconstruction is locally Lipschitz in (generator, primitive gradient, primitive value). One constant on the union of the two compact images gives [`ZeroJoinSetting.reference_bound`](../../lean-pressure/QS/Proofs/ZeroJoinMeridianReference.lean) on any compact subset of U. There ‖B − B⋆‖ ≤ C max(‖v‖, ‖∇Ψ − ∇ψ‖, |Ψ − ψ|) without dividing by A.

For (1) I used first differences in straight Euclidean directions instead of a Taylor grid in product charts. In a ball of directions about X the flux speeds lie between 1/2 and 2 along short segments. Point the ball toward the longer half of the flux interval. Subtracting two directional bounds controls the operator norm. If a fraction r of an input exponent is retained by one derivative, applying this twice gives fraction r² for the second derivative. Balancing the first difference against that second derivative gives fraction (1+r²)/2 for one derivative. Starting with compact boundedness, after n steps one retains at least n/(n+2). This works for every normed target, so it applies repeatedly to Fréchet derivatives. At F = 0 the step tends to zero directly.

Consequently order-zero angular averaging suffices. Interpolate Ψ − ψ, reconstruct the field, bound H by Dv, then use the pointwise product estimates for strain and transport. Interpolating the smooth residuals themselves proves (2) after any fixed number of differentiations.

## Remaining proofs

1. For `zeroJoin_fixed_mode`, bound every Cartesian component of the mode by ηM for each η > 0. The width can depend on the fixed n ≠ 0 and η. The missing work includes the closed meridian parametrization and integration, passage of the rows to scalar modes, commutation to obtain Pe and Ps₀, and the normalized limit (7)–(9). One must integrate the unmultiplied s₀ row for (9) and use the transport return estimate to get H·(A s₀) = 0 in the limit. A nonzero curvature point then contradicts normalization. This gives the finitely many low frequencies for the summation argument.
2. For `zeroJoin_high_modes`, the corresponding bound is ηM/n². One cutoff must work before choosing η, and a common width must work throughout the tail. The operator identity (10), finite mixed order of its leading coefficient from the geometry and joining jets, and the uniform differentiated Fourier and node argument (11) remain. This supplies the summable 1/n² tail.

Both are required by M250's `zeroJoin_local`, along with the proved mean estimate. To import these inputs in the mode proofs, separate the existing setting declaration from the module that currently houses both placeholders, or move the proofs to downstream modules. The present files import ZeroJoinEstimates for its setting. No isodynamic shortcut is used.

## Verification

On Lean commit `19ad764`, `LEAN_NUM_THREADS=1 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure X197 check.sh` passed the full pressure check. The audit checked 16,048 declarations. All 475 declarations in the 17 `QS.Proofs.ZeroJoinMeridian*` modules use at most `propext`, `Classical.choice` and `Quot.sound`. In particular, importing the setting has introduced no dependency on either open proof. The witness passes, and the audit lists exactly the two remaining lemmas above for companion 34. This is an internal Lean check.
