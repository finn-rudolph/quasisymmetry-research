# M246 result: 17 (`QS.DefiniteBoozerDisk`)

## Status

**17: proved except for one named `sorry` lemma**, `QS.DefiniteDisk.exists_local_disk`
(`lean-pressure/QS/Proofs/DefiniteDiskConstruction.lean`). `check.sh` passes; its axiom row reads
`QS.DefiniteBoozerDisk.proof  frozen  sorry: QS.DefiniteDisk.exists_local_disk`. No other sorry, axiom or
forbidden construct in the lane's modules. The witness is left to a separate lane, as the brief says.

No GAP found.

## The open lemma: what it needs and how it is used

```
exists_local_disk : ∀ U Γ B p s I, IsAngularFilling U Γ B p s I →
  ∀ Φ K Ψ A a F₀ A₀ Ψ₀ ε, HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
    HasPrimitiveSignature Γ K Ψ 2 ε → ∃ d : BoozerDisk, IsLocalDisk U Γ B p Φ d
```

It has the same hypotheses as 17. `IsLocalDisk` (`DefiniteDiskLocal.lean`) is the Boozer disk **in the original
units** (no normalization of `b(0)`, `db(0)`, `G(0)`, scale or arclength other than below). It asks only for:

* `0 < δ`, `0 < g`, `X` smooth on `ℝ × {ψ < δ}`, `X(domain) ⊆ U`, the fibers `X y = X y' ↔ z = z' ∧ l - l' ∈ ℤ·2πg`,
  `S > 0`, `X(0, 0) ∈ Γ`, the prescribed action `X(l + g t, z) = Φ_t X(l, z)`, and `‖X_l‖ = 1` on the axis;
* `β` smooth on the domain, `G, I, J, ω, p_phys` smooth on `[0, δ)`, `I = 2hJ`, `w = gω ≠ 0`;
* the field rows: `|B∘X| = b(z)`, `p∘X = p_phys(ψ)`, `B∘X = S⁻¹ W`, `B·X_l = G(ψ)`,
  `B·X_u = uβ - vJ(ψ)`, `B·X_v = vβ + uJ(ψ)`.

This is X162/geometry §4 with X164/audit §3. Each step is standard, but none is in the project yet: a product
section with `K = ∂_φ`, Morse coordinates with `Ψ - Ψ₀ = ε|z|²/2` on the section, the angular corrections of
density and longitudinal velocity by rotation integrals, the flux radius `√(2ψ)(cos θ, sin θ)`, the arclength
`l = gφ`, and the smooth division `β` of the covariant form. The slice theorem `QS.CoreAction.exists_orbitProduct'`
of M208 (proved) gives the product section. The Morse normal form, the smooth even-function division (Whitney) for
`G, I, J, ω, p_phys` and `β`, and the rotation integrals are what a further lane would have to add.

It is used once, in `exists_raw_core` (`DefiniteDiskConstruction.lean`):

1. `exists_linear` (`DefiniteDiskRotate.lean`): `db(0) ≠ 0`, because on the axis `∇|B|² = 2F₀κ` (04,
   `HasAxialStrength.gradient_eq`), `κ ⊥ B ∥ X_l` and `κ ≠ 0` (05, `curvature_pos`). If `db(0) = 0`, `κ` would be
   orthogonal to `X_l, X_u, X_v`. A constant rotation of `z` then gives `db(0) = κ du` with `κ = |db(0)| > 0`.
   `isLocalDisk_rotated` checks every clause; `u du + v dv`, `u dv - v du`, `u∂_v - v∂_u` and `S` are invariant.
2. `isRawDisk_of_local`, `rawCore_of_local` (`DefiniteDiskLocal.lean`) derive the remaining clauses of the raw disk
   and its local covering data:
   * the axis is smooth and closed (from `X` and the fibers);
   * the axis is all of `Γ` (one base point and the orbit clause of 05);
   * the axis curvature is positive (on the axis `X_l = B/|B|`, so `X_ll = (B/|B|)'(B/|B|)`, which 05 makes
     nonzero);
   * `b = |B∘X|` is positive and smooth;
   * `β` is periodic (`(u² + v²)β = u B·X_u + v B·X_v` off the axis, continuity on it);
   * the Jacobian `S = (G + ωI)/b²` (`|B|² = B·W/S`);
   * the generator `gX_l = K∘X` (differentiate the action);
   * the primitive `d(Ψ∘X) = w(ψ)(u du + v dv)` (`∇Ψ = B × K = (g/S) W × X_l` and triple products);
   * the sign `εw > 0` (`w` has no zero, so one sign, and the other sign contradicts the signed label of 06,
     `QS.PrimitiveRank.signedLabel`, proved).
3. `exists_leaves` (`DefiniteDiskLeaves.lean`) shrinks the flux interval to get the complete small leaves.
   * `Ψ∘X = G(ψ)` with `εG` strictly increasing.
   * The `Ψ`-levels of the signed label are the `ψ`-levels: the image of `X` is open (inverse function theorem), the
     levels are compact, the leaves are connected, and `t` is onto by the intermediate value theorem.
4. The change of units (`DefiniteDiskScale`, `DefiniteDiskNormal`, `DefiniteDiskCover`, `DefiniteDiskEquilibrium`)
   makes the normalized disk, and `DefiniteBoozerDisk.lean` assembles 17.

## Change of scale and normalization (explicit)

The raw disk has `b(0) = m > 0` and `db(0) = κ du`. The proof takes the field unit `b₀ = m` and the length unit
`e = κ/√m`, i.e. `DiskScale ⟨m, e⟩`, and the flux factor `r = κ/m`, so `m = e²/r²` and `κ = r m`. The scaled disk
(`scaled d m e r`) is:

* `X'(l, z) = e·X(l/e, z/r)`, `ψ' = r²ψ`, `δ' = r²δ`, `g' = e g`;
* `b'(z) = b(z/r)/m`, `β' = β(coord)/e`, `G'(h) = G(h/r²)/m`;
* `I'(h) = r²I(h/r²)/e`, `J'(h) = J(h/r²)/e`, `ω'(h) = ω(h/r²)/e`, `p'(h) = p(h/r²)/m²`.

It describes `B/m`, `p/m²` on `e·U` (`isEquilibrium_scale`). Then:

* `b'(0) = 1` and `db'(0) = κ/(r m) du = du`;
* `G'(0) = 1` comes from `G(0) = b(0)` on the axis;
* `I'(0) = 0`, and the speed is `g' = A₀'/b'(0)` (`axial_G`, `speed_eq`, `axial_strength_sq` in
  `DefiniteDiskNormal`);
* the action is reparametrized in time by `e`, and the leaves and primitive are unchanged as sets and functions of
  the point (`coversCore_scaled`).

## Departures from the source

* The construction is done in the original units, with all the normalizations of 17 at the end: one rotation for
  `db(0)` and one change of units. X162 normalizes earlier; the result is the same.
* The complete small leaves are obtained by shrinking the flux interval after the local construction, using the
  signed label of 06 rather than re-deriving the Morse picture.
* The sign `εw > 0` is derived from 06, not constructed.

## Proposed changes to frozen statements

None.

## What I noticed

* `IsBoozerDisk` is redundant: the Jacobian, `n ≠ 0`, the smooth closed axis, its curvature, `angular_zero`, and
  the positivity and smoothness of `b` follow from the other clauses. Given the action and the contravariant form,
  so do the generator, the primitive and the sign in `CoversCore` (the sign through 06). `db(0) ≠ 0` follows from
  04 and 05.
* Reusable lemmas:
  * `isEquilibrium_scale` (equilibria under `x ↦ e x`, `B ↦ B/m`, `p ↦ p/m²`);
  * `IsFluxFunction`, `strictMonoOn_level` (functions with `df = f'(ψ)(u du + v dv)` are level functions of `ψ`);
  * `isOpen_image` and `isCompact_level` (Boozer disk images and levels);
  * `eventually_mem` (small flux lies in any neighbourhood of the core);
  * `exists_leaves` (complete small leaves from a local disk);
  * `curvature_of` (the curvature of an arclength field line);
  * `isLocalDisk_rotated`;
  * `fderiv_strength_ne_zero`.
