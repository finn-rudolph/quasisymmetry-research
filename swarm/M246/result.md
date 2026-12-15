# M246 result: 17 (`QS.DefiniteBoozerDisk`)

## Status

**17 is proved except for one named `sorry` lemma**, `QS.DefiniteDisk.exists_local_disk`, in
`lean-pressure/QS/Proofs/DefiniteDiskConstruction.lean`.

* `check.sh` passes. Its axiom row reads `QS.DefiniteBoozerDisk.proof  frozen  sorry: QS.DefiniteDisk.exists_local_disk`.
* The lane's modules contain no other sorry, no axiom and no forbidden construct.
* As the brief says, the witness is left to a separate lane.

No GAP found.

## The open lemma: what it needs and how it is used

```
exists_local_disk : ∀ U Γ B p s I, IsAngularFilling U Γ B p s I →
  ∀ Φ K Ψ A a F₀ A₀ Ψ₀ ε, HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
    HasPrimitiveSignature Γ K Ψ 2 ε → ∃ d : BoozerDisk, IsBoozerChart U Γ B p Φ d
```

The hypotheses are those of 17. `IsBoozerChart` (`DefiniteDiskLocal.lean`) is the Boozer disk **in the original
units, with any longitudinal scale and orientation**. It asks only for the following.

* **The chart.**
  * `0 < δ`;
  * `X` smooth on `ℝ × {ψ < δ}` with `X(domain) ⊆ U`;
  * the fibers `X y = X y' ↔ z = z' ∧ l - l' ∈ ℤ·2πg`;
  * `X(0, 0) ∈ Γ`;
  * the prescribed action `X(l + g t, z) = Φ_t X(l, z)`.
* **Smoothness.** `β` is smooth on the domain, and `G, J, ω, p_phys` are smooth on `[0, δ)`.
* **The field rows.**
  * `p∘X = p_phys(ψ)`;
  * `B∘X = S⁻¹ W` with `W = X_l + ω(ψ)(u X_v - v X_u)`;
  * `B·X_l = G(ψ)`;
  * `B·X_u = uβ - vJ(ψ)` and `B·X_v = vβ + uJ(ψ)`.

This is X162/geometry §4 with X164/audit §3. The steps are standard, but none is in the project yet:

1. a product section with `K = ∂_φ`;
2. Morse coordinates on the section with `Ψ - Ψ₀ = ε|z|²/2`;
3. the angular corrections of density and longitudinal velocity by rotation integrals;
4. the flux radius `√(2ψ)(cos θ, sin θ)` and the longitude `l = gφ`;
5. the smooth division `β` of the covariant form.

What already exists and what is missing:

* The proved slice theorem `QS.CoreAction.exists_orbitProduct'` of M208 gives the product section (step 1).
* A further lane would have to add:
  * the equivariant Morse normal form;
  * the rotation integrals;
  * smooth division of even functions (Whitney), needed for the smoothness of `G, J, ω, p_phys` in `ψ` at the
    axis and of `β`.

The lemma should not be stronger than 17: undoing the change of units in 17's disk gives a Boozer chart. I have not
formalized that converse. If it holds, the lemma is exactly the content of 17 that does not follow from the rest.

It is used once, in `exists_raw_core` (`DefiniteDiskConstruction.lean`), which derives everything else:

1. `exists_oriented_chart` (`DefiniteDiskOrient`):
   * `g ≠ 0`, since `g = 0` would make `Φ_π` fix the axis point, against freeness;
   * the rescaling `l ↦ g l` gives `g = 1`;
   * then `S > 0`: `B = S⁻¹W` and `B ≠ 0` give `S ≠ 0`; on the axis `S = A₀/(F₀ g) > 0`
     (`gX_l = K = (A₀/F₀)B`, 05); and the domain is connected.
2. `exists_local_chart` (`DefiniteDiskTransverse`):
   * `εw(0) > 0` from the definite Hessian (06, `HasPrimitiveSignature.definite`). Along `t ↦ X(0, t, 0)`,
     `⟨∇Ψ, X_u⟩ = t w(t²/2)` and `∇Ψ = 0` on the core, so `w(0) = ⟨X_u, H X_u⟩`. `HK = 0` and `H` is symmetric,
     so this equals `⟨v, Hv⟩` for the part `v ⊥ K` of `X_u`, and `v ≠ 0` because `S ≠ 0`.
   * A smaller flux interval keeps `w ≠ 0`.
3. `isLocalDisk_normalized` (`DefiniteDiskChart`):
   * a rescaling of `l` gives arclength, because on the axis `|X_l| = |K|/g = (A₀/F₀)√F₀/g` (04, 05);
   * `b := |B(X(0, z))|`, which gives the strength row because `|B|` is invariant under the action;
   * `I := 2hJ`.
4. `exists_linear` (`DefiniteDiskRotate`):
   * `db(0) ≠ 0`. On the axis `∇|B|² = 2F₀κ` (04, `gradient_eq`), `κ ⊥ B ∥ X_l` and `κ ≠ 0` (05). If `db(0) = 0`,
     `κ` would be orthogonal to `X_l, X_u, X_v`.
   * A constant rotation of `z` gives `db(0) = κ du` with `κ = |db(0)| > 0`. Every clause is invariant
     (`isLocalDisk_rotated`).
5. `isRawDisk_of_local`, `rawCore_of_local` (`DefiniteDiskLocal`):
   * the axis is smooth and closed;
   * the axis equals `Γ` (one base point and the orbit clause of 05);
   * the axis curvature is positive (on the axis `X_l = B/|B|`, so the Frenet curvature is the field-line
     curvature, positive by 05);
   * `b` is positive and smooth;
   * `β` is periodic (`(u² + v²)β = u B·X_u + v B·X_v`, and continuity on the axis);
   * the Jacobian `S = (G + ωI)/b²`;
   * the generator `gX_l = K∘X` (differentiate the action);
   * the primitive `d(Ψ∘X) = w(ψ)(u du + v dv)` (`∇Ψ = B × K = (g/S) W × X_l`);
   * the sign `εw > 0`: one sign, since `w` has no zero, and the other contradicts the signed label of 06,
     `QS.PrimitiveRank.signedLabel`, which is proved.
6. `exists_leaves` (`DefiniteDiskLeaves`) shrinks the flux interval to get the complete small leaves.
   * `Ψ∘X = G(ψ)` with `εG` strictly increasing.
   * The `Ψ`-levels of the signed label are the `ψ`-levels: the image of `X` is open (inverse function theorem),
     the levels are compact, the leaves are connected, and `t` is onto by the intermediate value theorem.
7. The change of units (`DefiniteDiskScale`, `DefiniteDiskNormal`, `DefiniteDiskCover`,
   `DefiniteDiskEquilibrium`) gives the normalized disk, and `DefiniteBoozerDisk.lean` assembles 17.

## Change of scale and normalization (explicit)

**Normalizations in the original units** (steps 1–4 above):

* `l` is rescaled so that the axis is in arclength with `g > 0`;
* `S > 0`;
* `z` is rotated so that `db(0) = κ du` with `κ > 0`;
* `δ` is shrunk twice, once for `w ≠ 0` and once for the leaves.

**Change of units.** The raw disk has `b(0) = m > 0` and `db(0) = κ du`. The proof takes:

* the field unit `b₀ = m`;
* the length unit `e = κ/√m`, i.e. `DiskScale ⟨m, e⟩`;
* the flux factor `r = κ/m`, so that `m = e²/r²` and `κ = r m`.

The scaled disk (`scaled d m e r`) is:

* `X'(l, z) = e·X(l/e, z/r)`, `ψ' = r²ψ`, `δ' = r²δ`, `g' = e g`;
* `b'(z) = b(z/r)/m`, `β' = β(coord)/e`, `G'(h) = G(h/r²)/m`;
* `I'(h) = r²I(h/r²)/e`, `J'(h) = J(h/r²)/e`, `ω'(h) = ω(h/r²)/e`, `p'(h) = p(h/r²)/m²`.

It describes `B/m` and `p/m²` on `e·U` (`isEquilibrium_scale`). Then:

* `b'(0) = 1` and `db'(0) = κ/(r m) du = du`;
* `G'(0) = 1` comes from `G(0) = b(0)` on the axis;
* `I'(0) = 0`, and the speed is `g' = A₀'/b'(0)` (`axial_G`, `speed_eq`, `axial_strength_sq` in
  `DefiniteDiskNormal`);
* the action is reparametrized in time by `e`, and the leaves and primitive are unchanged as sets and functions of
  the point (`coversCore_scaled`).

## Departures from the source

* The construction works in the original units, with all of 17's normalizations at the end (orientation, arclength,
  one rotation for `db(0)`, one change of units). X162 normalizes earlier; the result is the same.
* The complete small leaves are obtained by shrinking the flux interval after the local construction, using the
  signed label of 06 instead of re-deriving the Morse picture.
* `w ≠ 0` and the sign `εw > 0` are derived from 06, not constructed: from the definite Hessian at the axis, and
  from the signed label away from it.

## Proposed changes to frozen statements

None.

## What I noticed

* `IsBoozerDisk` is redundant.
  * These follow from the other clauses and 04–06: the Jacobian, `n ≠ 0`, the smooth closed axis and its curvature,
    `angular_zero`, the positivity and smoothness of `b`, the periodicity of `β`, `w ≠ 0` near the axis, `S > 0`,
    and `db(0) ≠ 0`.
  * In `CoversCore`, the generator, the primitive and the sign follow from the action and the contravariant form
    (the sign through 06).
* Reusable lemmas:
  * `isEquilibrium_scale` (equilibria under `x ↦ e x`, `B ↦ B/m`, `p ↦ p/m²`);
  * `IsFluxFunction`, `strictMonoOn_level` (functions with `df = f'(ψ)(u du + v dv)` are level functions of `ψ`);
  * `isOpen_image`, `isCompact_level`;
  * `eventually_mem` (small flux lies in any neighbourhood of the core);
  * `exists_leaves` (complete small leaves from a local disk);
  * `curvature_of` (the curvature of an arclength field line);
  * `speed_zero_sign` (`w(0) = ⟨X_u, H X_u⟩`);
  * `fderiv_strength_ne_zero`, `positive_of`;
  * the chart transformations `rotated`, `normalized`, `withFlux`.
