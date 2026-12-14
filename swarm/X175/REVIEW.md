# X175 statement referee report · careful review

2026-12-14 04:34:41 EST (from `date`). Reviewed commit `befe36715328f8da8ae0345153ebd43ad1969ec1` (tracked tree
clean). Referee: Fable 5.2, cores 0–3, 4 GB.

## Important

**All six statements and all eleven definition files are FAITHFUL. No edit is required.** The Lean text says what
companions 17–19, the graph entries [75fd8d98] and [b29712d1], X162/geometry §4, X162/disk §§1–3 and the three
English files say, with the same hypotheses, quantifiers, domains, signs and numerical coefficients. I found no
junk value that can satisfy a hypothesis or a conclusion, and no error in any of the three texts.

**The package check passes on my rerun** at this commit (build and axiom audit included; see
[The check](#the-check)). The six new proofs are whole `sorry` stubs, as the brief allows, so **nonvacuity is not
yet proved in Lean**.

My own exact checks (not Lean proofs; see [Witnesses](#witnesses) and [The check](#the-check)):

- the row recursion of 19, transliterated from the Lean definitions, gives the same ten rows as X162's reviewed
  `cartesian.py` at random rational jets, in both of X162's regimes;
- every clause of `HasIncrementsOn` (direct change, pivot, all eleven increments) holds on unconstrained random
  input with free shear, pressure jets, `c03` and all six pairs;
- the fields of the witness of 17 satisfy the equilibrium, action, axial and Hessian identities for both signs.

Nothing here changes the graph or another lane's work. Three facts the user should have in view:

1. 17 covers only a definite Hessian of the **action primitive**, as companion 17 assigns. The other clauses of
   [75fd8d98] (a definite arbitrary label, a definite pressure Hessian, the full-profile hierarchy, formal rotation
   from constant curvature and tilt) are in none of 17–19 (difference 1).
2. 18 does not contain the links to 03, `H = w r_h` and `∂_l β = −ω h` of X162/disk §1. Companion 18 calls the
   first "a separate check via 03" (ambiguity 1).
3. The physical halves of the witnesses of 18 and 19 are existence claims for a Boozer disk. They are not
   elementary: a proof goes through 17, its witness and the gauge step of 18 (ambiguity 4).

Order of reading: the blind packet and Mathlib (phase 1, [back_translation.md](review/back_translation.md),
unchanged since 04:15, sha256 `0c1a4b671272f76d…`); then `rules/COMMON.md`, `lean/README.md`,
`lean-pressure/README.md`, the [brief](BRIEF.md), [notes](NOTES.md), [result](result.md), the three English files,
the commented originals, the register, the proof stubs and
[the interface tests](../../lean-pressure/QS/Tests/DiskInterfaces.lean); and the sources: graph
[75fd8d98](../../knowledge/graph/75fd8d98.md) and [b29712d1](../../knowledge/graph/b29712d1.md), the
[contract](../../rounds/R24/formalization/README.md),
[companions 17–19](../../rounds/R24/formalization/companions.md#the-definite-disk), the
[finite-equation design](../../rounds/R24/formalization/implementation.md#mathematical-producer-and-consumers),
[X162/geometry §§3–4](../X162/geometry.md#4-a-direct-definite-boozer-disk), [X162/disk](../X162/disk.md) (all),
X162/force_free, [cartesian.py](../X162/cartesian.py), [terminal.py](../X162/terminal.py),
[level6.py](../X162/level6.py) with both transcripts, X162/REVIEW, [X164/audit §§1–4](../X164/audit.md) and REVIEW,
Q5 §§4a–d, X152/REVIEW "Equations and pilot", X28 H0–H6, and the frozen English and Lean of 05, 06 and 41. I did
not reread the inner proofs: this review is about what the statements say, not whether [75fd8d98] and [b29712d1]
are proved.

## Verdicts

### Statements

| Statement | Verdict | Basis |
|---|---|---|
| `QS.DefiniteBoozerDisk` | **FAITHFUL** | Companion 17, X162/geometry §4, disk §1, X164/audit §3. For every filling, every core data of 05 and a rank-two signature of 06 with sign `ε`: positive scales `b₀, d` with `b₀² = F₀`, and a normalized disk for `B(·/d)/b₀`, `p(·/d)/b₀²` on `d·U`, with `g = d A₀/b₀`, axis image `d·Γ`, `X(l + gt, z) = Φ′_t X(l, z)`, `g X_l = K′(X)`, `d(Ψ′∘X) = w dψ`, `ε w > 0` on `[0, δ)`, and each level `ψ = h` equal to the whole dilated leaf `s = t(h)` for an increasing bijection `(0, δ) → I ∩ (−∞, t₀)`. The hypotheses are exactly the outputs of 05 and 06 at `d = 2`. |
| `QS.DefiniteBoozerDisk_witness` | **FAITHFUL** | The English witness: for every `p₀` and both signs, the varying field of 41 (`ε = −1`) or its reflection `2·resonant − varying` (`ε = 1`), `p = p₀ − 10 s`, rotation about the vertical axis, `Ψ = ε s`, `A = 1`, `a = ε`, `F₀ = A₀ = 1`, `Ψ₀ = 0`. It asserts the three hypotheses of 17 in the same argument order. |
| `QS.RadialTransport` | **FAITHFUL** | Companion 18, X162/disk §§1–2, X164/audit §3. For every normalized disk: the force equation, the mean equation, the form with `+ω_ψ I`, and `⟨β⟩` a smooth profile; a second disk of the same equilibrium by `θ̃ = θ − c03·q`, `l̃ = l + V(ψ)`, `V(0) = 0`, same `g` and profiles, possibly smaller `δ`, in both gauges; and for every disk in the gauges one family of pairs with the split `β = β_part + H`, transport, both means, the jets, the oscillator law at rate `m n`, and the alternative "flat and no pairs" or "not flat and `gω = p/h` on `[0, δ₀)` with only `h ∣ m`". |
| `QS.RadialTransport_witness` | **FAITHFUL** | The English witnesses: a disk with `n < 0`, `p_ψ(0) ≠ 0`, `c03 ≠ 0`, `⟨β⟩(0) ≠ 0`; such a disk in the gauges; and `r² cos(2θ + l)` transported at `g = 1`, `ω = −1/2` with second radial coefficient 1. |
| `QS.PressureRows` | **FAITHFUL** | Companion 19, X162/disk §3, `cartesian.py`, `terminal.py`, the implementation design. For every disk in the gauges: pairs with the split of 18 and, for the same pairs, regularity, the selection `CompatibleOn`, periodic `k, τ, σ`, the shifted rates, the reconstruction of `S, G, β` through degrees 5, 6, 4 and of `X − γ` through 5, and Riccati with the ten rows on all of ℝ. Separately, for all abstract smooth input on an open arclength set with `k > 0`, `n ≠ 0` and the six oscillator laws: the direct change `R H*_{m−1}/(m+1)`, the pivot `c₁ = 0`, and the table of eleven increments, coefficient for coefficient. |
| `QS.PressureRows_witness` | **FAITHFUL** | The English witnesses: a disk in the gauges with `n < 0`, `p_ψ(0) ≠ 0`; and abstract data with `g = 1`, `n = −1`, zero shear and pressure jets, Riccati, compatibility, and all six pairs of squared length one. |

### Definition files

| File | Verdict | Remarks |
|---|---|---|
| `QS/Defs/BoozerDisk.lean` | **FAITHFUL** | `ψ = (u² + v²)/2`, `S = X_u·(X_v × X_l)`, `W = X_l + ω(u X_v − v X_u)`. `IsBoozerDisk` is the English definition clause for clause: fibres exactly the `2πg` shifts, unit-speed embedded axis with positive curvature, `b(0) = 1`, `db(0) = du`, `G(0) = 1`, `I = 2ψJ`, `gω ≠ 0` on all of `[0, δ)`, `B = W/S`, `S = (G + ωI)/b²`, and the three covariant pairings in Cartesian form. `n_ne_zero` follows from `transverse` and `g_pos`. |
| `QS/Defs/DiskScaling.lean` | **FAITHFUL** | `B′(dx) = B(x)/b₀`, `p′ = p/b₀²`, `Ψ′(dx) = d²Ψ(x)/b₀`; then `∇Ψ′ = B′ × K′` with `K′(dx) = d K(x)`, the generator in `CoversCore`. `primitive` reads `d(Ψ′∘X) = gω (u du + v dv)`. `leaves` asks for the whole leaf, not a subset. All inverses stand behind `0 < b₀`, `0 < d`. |
| `QS/Defs/TransportPairs.lean` | **FAITHFUL** | `slot j m`: `1 ≤ m ≤ j`, same parity. `OscillatesOn` is `D(a + ib) = i m n (a + ib)`. `amplitude` follows from `transport`. `IsReducedSpeed`: `p ≠ 0`, `h > 0`, coprime, `w = p/h`. |
| `QS/Defs/DiskGauges.lean` | **FAITHFUL** | `mean` is the average over the circle through `z` at fixed `l`; `R = u∂_v − v∂_u`; `slope` is `d/dψ`, one-sided at 0; `c03` is the `v³` coefficient. `HasRadialForce` is disk (1) with the right derivative on `G`, `I` alone, plus the form with `+ω_ψ I`. `IsGaugeChange` has `c = −c03` and `β − 2cI − G V_ψ`, as the covector `G dl + I dθ + β dψ` transforms. |
| `QS/Defs/DiskTransport.lean` | **FAITHFUL** | `particular = (p_ψ/ω)·(1/2π)∫₀^{2π} t (S − ⟨S⟩)(l, T_t z) dt`, the mean-free solution of `ω R β_part = p_ψ(S − ⟨S⟩)`. `radialJet` is the coefficient of `r^j` on a signed diameter. `Flat` is vanishing of all radial jets, not `H ≡ 0`. `HasPlateau` asks exact constancy on `[0, δ₀)`. `zero_slope` is immediate from the definition. |
| `QS/Defs/PressureProfiles.lean` | **FAITHFUL** | `x = −nσ`, `p_d = Dk/k + x`, `Y_c = τ − I₂ + n/k²`. `RiccatiOn` and `RatesOn` are disk §3 and its (3); under `RegularOn` they are equivalent (checked exactly). `CompatibleOn` is the selection of [b29712d1]: `c03 = 0` and either no tested pair, or `j₂ = j₄ = 0` with `g n = p/h` and support in `h ∣ m`. `Gc` is not used by 17–19. |
| `QS/Defs/DiskPolynomial.lean` | **FAITHFUL** | Polynomials in `u, v` with functions of `l` as coefficients. `D` differentiates each coefficient; `integralV` is `∫₀^v`. `deriv` is only evaluated where the coefficients are smooth (open `J`, or ℝ for a disk). |
| `QS/Defs/PressureSources.lean` | **FAITHFUL** | `strength`, `invStrengthSq`, `combined` (`h₂, h₄, h₆` of the English, from `ℋ_ψ = −p_ψ⟨S⟩ + ω_ψ I` with `ψ = q/2`), `longitudinal = ℋ − ω q J`, `density`, the inverses of `R` on degrees 1–4, `1/ω` through `q`, the harmonics `Re, Im (u + iv)^m`. Term for term the `data()` of `cartesian.py`. |
| `QS/Defs/PressureShape.lean` | **FAITHFUL** | Frame order `(N_f, L_f, T_f)`, right-handed; `Xl` is the Frenet derivative with `DN_f = −kT_f + τL_f`; `leading = (u/k, k(σu + v), 0)`; steps with pivots `m`, `−2k`, `1/k` and `f = (m+1)c₁/(m(m−1)nk)`; `terminal` takes both disk derivatives before the degree. Uses `X_l` where `cartesian.py` uses `W`; the two agree identically (difference 14). |
| `QS/Defs/PressureRows.lean` | **FAITHFUL** | `Q_m = (m−1) n c₀`, `C_{mi} = c_i`; `P4 ⊂ P5 ⊂ P6` with Riccati in `P4`; `deltaQ`, `deltaC` compare with the same data less the pairs of degree `m − 1`. The eleven formulas are the table of X162/disk §3, with `e` for its `d`. |
| `QS/Defs/PhysicalPressureRows.lean` | **FAITHFUL** | `jet` is the `u^i v^j` Taylor coefficient; `fluxCoeff f a` the coefficient of `q^a`, so `pp, pp2, pp4 = p′(0), p″(0)/2, p‴(0)/8`. `jet d.b 0 3` unfolds to `c03`. `tilt = X_u(l, 0)·L_f/k`. `HasPressureRows` is the English list. |

Junk values: the lists in [back_translation.md §§2, 4, 6](review/back_translation.md) stand after the comparison.
Every derivative is taken where the function is smooth (an open set, or within `[0, ∞)` at a flux in `[0, δ)`),
every inverse stands behind a positivity or nonvanishing clause, natural-number subtraction never truncates in a
clause that is used, and the record fields are never evaluated where they are unconstrained.

## Blind phase against the sources

My blind reconstruction agrees with the English and the sources on every hypothesis and conclusion. The 13 points
I set aside in [back_translation.md §9](review/back_translation.md) resolve as follows.

| Blind point | Resolution |
|---|---|
| 1. The label increases outward; `t(h)` increasing | Contract item 4 ("increasing outward") and the frozen `inside`. Geometry §4: `ψ` has positive derivative in the radius. 06 gives `σ(Ψ − Ψ₀)` increasing in `s`. |
| 2. Leaves below some `t₀` only; `X(domain) ⊆ U` | Companion 17: "on the same small tori", "Restrict the domain enough". The English has the same `t₀` and bijection. |
| 3. Profiles one-sided smooth on `[0, δ)`; `ω ≠ 0` on all of it | Geometry §4: radial functions "are smooth functions of ψ by the evenness argument". Companion 17: "Restrict the domain enough that S and w do not vanish". |
| 4. Normalizations and two scales | Disk §1: "choose length units with b = 1 + u_d + O₂", `G(0) = 1`, `I(0) = 0`, "With unit axial strength, A₀ = g". `g = d A₀/b₀` is that sentence in the original units. |
| 5. Core data and rank two as hypotheses; `ε` both Hessian sign and sign of `w` | Companion 17: "Uses 06". Geometry §4: `Ψ − Ψ₀ = εt`, `ν = ε/J`, `w = ν/q` with `J, q > 0`. In the disk `d(Ψ′∘X) = w dψ` already follows from `B = W/S` and `g X_l = K′`, so the sign clause is consistent with the orientation `S > 0`. |
| 6. Gauge may shrink `δ`; `θ̃ = θ − c03 q`, `V(0) = 0` | Disk §1: "First choose t = t₁ q_d … Then choose v′ to remove the mean, using G(0) = 1". X164/audit §3: "using G_l ≠ 0". |
| 7. Mean-free particular; `Flat` is not `H ≡ 0`; exact initial plateau | Disk §§1–2: "The inverse has zero mean"; "Infinite families of shrinking plateaus with no initial plateau can at most give a flat difference"; nonzero "for all sufficiently small positive radii". |
| 8. Oscillator law for all `(j, m)` on ℝ | Disk (2) on a plateau. In the flat alternative all pairs are zero, so the content is the same. |
| 9. Orders 5, 6, 4, 5; Riccati stated twice | Disk §3: "ten identities through shape degree five are level six … with β through four"; "Riccati is equivalent to" (3). |
| 10. Second half of 19 is algebra on any open set | Disk §3: "increments holding all earlier data fixed"; the design note; the lane's report. |
| 11. Witness gaps | See [Witnesses](#witnesses) and ambiguities 4–6. |
| 12. Redundant clauses | Harmless (differences 9, 12, 17). |
| 13. Definitions not reached | They belong to the frozen files of X171–X174 and to other statements; `Gc` is for 20 onward. |

## Differences between source, English and Lean

Each difference is an error, harmless, or an ambiguity. **I found no error.** English and Lean agree clause for
clause; almost all differences below are between these two and the sources.

| # | Difference | Class | Flagged by the lane |
|---|---|---|---|
| 1 | [75fd8d98] also has a definite arbitrary label, a definite pressure Hessian, the full-profile hierarchy and formal rotation from constant curvature and tilt. 17 has only the definite primitive. | Harmless for this lane: companion 17 assigns only "the signed primitive". | Yes ("Scope matters") |
| 2 | Sources normalize strength and length "by constant scaling". Lean and English carry the scale as `DiskScale` with `b₀² = F₀`, `g = d A₀/b₀` and state the disk for the rescaled equilibrium on `d·U`. | Harmless; the same content in the original units. | Yes |
| 3 | Sources: "on the same small tori". Lean and English: `t₀ ∈ I` and an increasing bijection `(0, δ) → I ∩ (−∞, t₀)` with each `ψ`-level the whole dilated leaf. | Harmless sharpening; it follows from 06's signed label and connected leaves. | Yes |
| 4 | Sources: `I = (1/q − A)/w`, "I = O(q_d)". Lean: a smooth `J` with `I = 2ψJ`. | Harmless: smooth division by `ψ`. `J` is not the current. | Yes |
| 5 | English 17 also states the Boozer forms off the centre, flux `2πψ`, `θ = ϑ_B − Nφ_B`, `w = ι − N`, `G = B′·K′/g`. No separate Lean clause. | Harmless: the first, second and last follow from the clauses; the marking is 42's subject. | Yes |
| 6 | X162/disk §1: `H = w r_h` and `∂_l β = −ω h`. Not in Lean or English 18. | Ambiguity 1. | Yes |
| 7 | X162: arbitrary flux translations `t(ψ)`, `v(ψ)`. Lean and English: the one with `t = −c03·q`, `V(0) = 0`, and a possibly smaller `δ`. | Ambiguity 2. | Yes |
| 8 | Companion 18: "A first nonzero pair has constant positive squared amplitude". Lean and English: every pair vanishes identically or has constant positive squared length. | Harmless: X162/disk §2 says it of every nonzero pair, and it follows from the oscillator law. | Partly (the clause yes; the wording of the companion no) |
| 9 | Disk (2) states the oscillator law on a plateau. Lean states it for all pairs in both alternatives. | Harmless: in the flat alternative the pairs are zero. | No |
| 10 | Lean and English list smoothness, `l`-independence, zero mean and the angular equation of `β_part`, and the rotation-integral formula. X162 says "zero mean and smooth by the rotation integral". | Harmless; the formula is geometry §4's primitive. I checked that it inverts `R` on mean-free sources. | Yes |
| 11 | English 18 witness: "Use the negative-sign example of 17 with flux translations". Lean: bare existence of such a disk. | Ambiguity 4. | Partly ("translations of 17") |
| 12 | `HasRadialSplit.zero_slope` and `IsPeriodicFamily.amplitude` follow from the other clauses. | Harmless redundancy; both are in the English. | No |
| 13 | `cartesian.py` adds the pairs only on a plateau (`j₂ = j₄ = c03 = 0`) and has no pairs with variable transform. Lean keeps all inputs free in the definitions and puts the selection in `CompatibleOn`; the increments are claimed with free shear. | Harmless: disk §3 "holding all earlier data fixed", and X151's quartic use needs free transform jets. True on unconstrained input by my exact check. | Yes |
| 14 | `cartesian.py`: `W·W − ω W·RX` and `W` in the determinant; terminal as `[E_θ − RE/(m+1)]_{m+1}/q`. Lean: `W·X_l`, `X_l` in the determinant, and the curl divided by `m + 1`. | Harmless: `X_l = W − ω RX`, `RX = u X_v − v X_u` lies in the span of the first two columns, and (4) of disk §3. The rows agree exactly in my check B. | Yes |
| 15 | Lean and English match `G` through degree 6; the recursion reads it through 5. | Harmless: disk §3 gives the degree-six coefficient from the mean equation; `cartesian.py` computes it. | Yes |
| 16 | English 19 and the report give bounds on the number of axial derivatives (`3(m−1)`, `3(m−1)+1`, 13 at `m = 5`). No Lean clause. | Harmless: a remark for implementers. My series lose exactly 13 orders at `m = 5`, consistent with it. | Yes |
| 17 | `HasPressureRows` has both `RatesOn` and Riccati (inside `P6`). | Harmless redundancy; both are in the English, and (3) of disk §3 says they are equivalent. | Yes |
| 18 | X162/disk writes `(c, d)` for the higher pair; Lean writes `(c, e)` because `d` is the data. English keeps `(c, d)`. | Harmless naming. | No |
| 19 | English: functions on the disk, on `[0, δ)`, on an arclength set. Lean: total functions constrained only there. | Harmless. | Yes |
| 20 | The witness of 19 lists compatibility and Riccati, which the increments do not need; the English names explicit data (`k = 1`, `τ = σ = 0`, `I₂ = −1`, `(cos ml, −sin ml)`), the Lean asks existence. | Harmless: the named data satisfy every listed clause (checked by hand). | Yes |
| 21 | [b29712d1]: "A new β_j adds ∂_θ β_j/(j+2) to the terminal skew row". Lean `direct`: `R H*_{m−1}/(m+1)` at `m = j + 1`. | Harmless; the same. | No |

## Ambiguities for the user

1. **Links to 03 in 18.** `H = w r_h` and `∂_l β = −ω h` left out (lane; companion 18: "can be a separate
   check via 03"), or added. Recommend: keep. 18 quantifies over a bare disk with no action or defect in scope,
   and the lane says none of the four applications needs them.
2. **The gauge change in 18.** The specific change `θ̃ = θ − c03·q`, `l̃ = l + V(ψ)`, `V(0) = 0`, with `δ` allowed
   to shrink (lane), or any flux translations (X162). Recommend: keep; the specific one pins the new disk and is
   what X162 uses.
3. **Scope of 17.** Only a definite Hessian of the action primitive (lane, companion 17), or also a definite
   label or pressure Hessian ([75fd8d98]). Recommend: keep; the rank split of 06 is on the primitive.
4. **Physical witnesses of 18 and 19.** Bare existence of a disk with the listed properties (lane), or the named
   disk of 17's example. Recommend: keep. Explicit Boozer coordinates of the example are not elementary; the
   proof applies 17 to its witness with `ε = −1` (which forces `n < 0`), then the gauge step of 18 and its inverse.
5. **A physical disk with a nonzero transported jet.** None is stated; the non-flat branch is tested only by the
   isolated transport law. An axisymmetric disk has `H ≡ 0`, so none exists if the endpoint theorem holds.
   Recommend: accept; the plan says not to demand a witness for an impossible branch.
6. **A constant-pressure witness for 17.** None is stated; the tested pressure is `p₀ − 10 s` for every `p₀`.
   The theorem allows constant pressure. A rank-two force-free candidate exists but needs a logarithm and a
   square root: `ψ = z² + κ(R² log R − (R² − 1)/2)`, `F² = F₀² − 4(1 + κ)ψ`, `B = F∇φ + ∇φ × ∇ψ`, `κ > 0`
   ([check](review/forcefree_check.py); the filling clauses are not checked). Recommend: accept now; add it only
   if a later force-free statement wants its own nonvacuity.
7. **Generality of the increments in 19.** Any open arclength set with only `RegularOn` (lane), or only physical
   or plateau data. Recommend: keep; it is true in this generality (check A) and X151's quartic test uses it.

## Witnesses

Stated: three, each in the English file of its statement. Proved: none; all three are whole `sorry` stubs. The
brief limits small proofs to elementary checks of definitions and keeps mathematical proofs for Opus, so this is
within the brief.

Do they test the hypotheses? Yes.

- `DefiniteBoozerDisk_witness` meets all three antecedents of 17, for both signs and every pressure constant,
  with nonconstant pressure and strength varying on every leaf. It does not state the conclusion.
- `RadialTransport_witness` meets the antecedent of 18 with both gauge quantities nonzero, so the gauge step is
  not empty, and the antecedent of its third part (a disk in the gauges), each with `n < 0` and `p_ψ(0) ≠ 0`.
  Its third clause shows that the transported class has a non-flat member on a denominator-two plateau.
- `PressureRows_witness` meets the antecedents of the first half of 19 (a disk in the gauges with pressure
  slope) and of the second half (`RegularOn ℝ`) with every pair that the increment formulas mention active.
- Not tested: a physical non-flat `H` (ambiguity 5), constant pressure (ambiguity 6), and `n > 0` on a physical
  disk except through 17's witness with `ε = 1`.

My own checks ("internally checked" in the sense of COMMON.md; none is a Lean proof):

- [rows_check.py](review/rows_check.py), [output](review/rows_check.txt), exit 0, 198 exact checks, about one
  minute. Part C, sympy, Cartesian, from the Lean definitions of the example fields: for `ε = ±1`, divergence,
  force balance with `p₀ − 10 s`, `B·∇s = 0`, `∇Ψ = B × K = ε∇s`, `B·K = 1`, the decomposition, `Ks = KF = 0`,
  `[K, B] = 0`, `div K = 0`; on `Γ`: `F = 1`, `dp = 0`, `K = B`, `Ψ = 0`, `dΨ = 0`, curvature vector `−x`,
  `∇F = 2DT·T`, Hessian `ε(8 e_R e_Rᵀ + 2 e_z e_zᵀ)`, which kills `K` and is definite of sign `ε` on the normal
  plane; and two points of one leaf with different strength.
- By hand: `r² cos(2θ + l)` satisfies the five clauses of `IsTransported 1 1 (−1/2)` and has second radial
  coefficient 1; the data named in the English witness of 19 satisfy the oscillator laws, Riccati
  (`−2 = 2 I₂`) and `CompatibleOn` with `p = −1`, `h = 1`; starting from a disk in the gauges, the inverse of a
  gauge change with `c ≠ 0` and `V(h) = h` gives `c03 ≠ 0` and `β(·, 0) = 1`.
- Lean, compiled by the check: [DiskInterfaces](../../lean-pressure/QS/Tests/DiskInterfaces.lean) feeds the
  rank-two output of 06 through 17, the gauge step of 18 and both halves of 19, and obtains P6, P5, P4, the row
  `C 4 3` and the increments for the same disk and pairs. So the three statements fit one another.
- Not checked by me: the chart, compactness and connectedness clauses of the filling for the reflected field,
  or any clause by a Lean proof.

## The check

`SW_CORES=0-3 SW_MEM_GB=4 swarm/sw lean-pressure X175 check.sh` on the files of `befe367` (tracked tree clean),
exit 0, [output](review/check_befe367.txt):

- register: 76 rows, 48 frozen, 166 project files;
- forbidden constructs: 0 hits;
- build: exit 0, 28 declarations with `sorry`, all whole proofs in `QS/Proofs/` (22 inherited, 6 new);
- axioms: 2257 declarations, only `propext`, `Quot.sound`, `Classical.choice`, and `sorryAx` in `QS/Proofs/`,
  `QS/Lib/`;
- status: the six X175 proofs are `draft`, `sorry`;
- result: **PASS**. The numbers are those the lane reports.

Also run:

- The blind packet against the commit: 30 files, identical to the committed files with comments and blank lines
  removed (my own comparison, before reading anything else in phase 2).
- `python3 lean-pressure/interfaces.py --files`: 17 paper statements, 0 import problems,
  [output](review/interfaces.txt). My own closure of the six targets: 14, 13, 9, 9, 15, 9 project modules, all
  in `QS/Defs` and `QS/Statements`; no `QS/Data`, `QS/Lib`, `QS/Proofs` or `QS/Tests` module, so the M190 pilot
  tables cannot affect a statement.
- No data file belongs to these statements, so there is no generator to rerun.
- Check A of [rows_check.py](review/rows_check.py): the definitions of `DiskPolynomial`, `PressureSources`,
  `PressureShape` and `PressureRows`, transliterated from the Lean text, with coefficient functions as exact
  rational power series in `l`. On two random inputs with free `j₂, j₄`, pressure jets, `c03 ≠ 0`, random
  `k, τ, σ` (no Riccati imposed) and all six pairs: the leading term and each solved shape kill the three
  residuals through the solved degree; the degree-zero curl is the Riccati expression; `RatesOn` differs from
  Riccati by the factor `−n/k²`; the shape through `m − 1` does not see the pairs of degree `m − 1`; `direct`,
  `pivot` and all eleven increments hold as series to order at least 11; and the general form
  `ΔC_{mi} = ρ_i/(m+1)`, `ΔQ_m = ((m−1) n ρ₀ + Dρ₁ − 2 p_d ρ₁)/(m+1)` of disk §3 holds. All ten rows are nonzero
  on this input, so the test is not empty.
- Check B: the ten rows `Q`, `C` of that transliteration at `l = 0` equal the rows of
  [cartesian.py](../X162/cartesian.py) `raw(top=5)` evaluated at the same jets, at two random rational points in
  each regime of [level6.py](../X162/level6.py): the plateau with all six pairs and `c03 = 0` (342113 terms, the
  count of [plateau.txt](../X162/plateau.txt)) and variable transform with `j₂, j₄, c03` free and no pairs
  (305930 terms, as [variable.txt](../X162/variable.txt)). The jets satisfy Riccati, which X162's derivation
  builds in. Agreement at random points is overwhelming evidence, not a proof of identity.
- Limits of A and B: they test my reading of the Lean definitions, not the Lean terms, and say nothing on
  whether a physical disk satisfies the rows (that is [b29712d1], accepted in X162/REVIEW).
- The build was cached from the lane's run. The sandbox has no systemd user scope; the runner's cap of
  4096 MB applied.

sha256 of the seventeen reviewed draft files, for the freeze:

~~~
016244fd82c07e9a440c2b6ae4ba6cafd6450275e2c1362ec47b456c278b621a  QS/Defs/BoozerDisk.lean
103c1e9b56c89bc7f65efabc96d56ec46748354896a3d22932f2a54072f31a30  QS/Defs/DiskScaling.lean
7861de51bbcdf60732d6dfad01544900c537bdd8689a3873a87b8315e0349e31  QS/Defs/TransportPairs.lean
ea6870eb538e37f8370e3c5c3c4b2c5ab84ef4c7ae2a303b3ae126bb8167db9e  QS/Defs/DiskGauges.lean
6da493c89d6dd8a988bf4170380e65c9d5fc6e7c5fc8bff92f211fec298486c5  QS/Defs/DiskTransport.lean
aa5f8684f8009280e1b29ea14323c406b6bc304df93802727debc7e2bec99af7  QS/Defs/PressureProfiles.lean
12dd67e335a7d331e4b4e37656686f735283fe4caf6b4b4a64c9f0ab395f3d92  QS/Defs/DiskPolynomial.lean
dd064429e8ee75ed8541085a72281e6c1f48fc546c2dc7947db1fcd22047683f  QS/Defs/PressureSources.lean
a31fa9d26c06282adede6ebe7e01de52b205a707994cfd19314a534299bf275e  QS/Defs/PressureShape.lean
1d3b0a1a5c82dcb7b677895dfc3ba6baf60b526fea22f1bad23c675fdb028c3f  QS/Defs/PressureRows.lean
9b6a95e37b92fece4f2776fcce09cd362600e865d94577946f9d8fa7e7fb7fd4  QS/Defs/PhysicalPressureRows.lean
18146d21f7d2a8ca338970812862e5b7e88466119f93a578f7f88d123c2d0e4e  QS/Statements/DefiniteBoozerDisk.lean
64f05699b7bd242a2dff6e85f64df7cea7227a5aea86eea54200110e3ebdb5bc  QS/Statements/DefiniteBoozerDisk_witness.lean
c7d6123260a8dda43301542e61a40be10dfdf121ca3905db79136fe5accbb586  QS/Statements/RadialTransport.lean
990a1a2d9593039d9749346e87d857428c831eb8da8720fd5eca2819aed16f1f  QS/Statements/RadialTransport_witness.lean
148c0e1087c29e612b6744b3142d5d182ae623208bf6f2cb97784f6935cf15ba  QS/Statements/PressureRows.lean
7b8ec89adb9960d27067c80b6ca5d71840209020524cac3226fd68a5bbc80669  QS/Statements/PressureRows_witness.lean
~~~

## For the proof lanes

These change no statement.

1. In `IsBoozerDisk`, `n_ne_zero` follows from `transverse` at `h = 0` and `g_pos`. `∇p = 0` on the axis follows
   from `pressure`, so `∇b = k N_f` there and `leading` is forced: `X_u = N_f/k + kσ L_f`, `X_v = k L_f`.
2. In `CoversCore`, `primitive` follows from `IsBoozerDisk`, `generator` and `∇Ψ = B × K`:
   `dΨ′(X_u) = gω u`, `dΨ′(X_v) = gω v`, `dΨ′(X_l) = 0`. The definite Hessian then gives `ε w(0) > 0`.
   Both scales are forced: `b₀ = √F₀`, and once the strength is normalized `d` is the linear strength
   coefficient in flux coordinates (disk §1: dilation by `d` divides that coefficient by `d`).
3. In 18, `mean_profile` and `averaged` come from averaging `force` and `l`-periodicity of `β`. The zero
   `l`-integral of `H` needs each Fourier term separately: where the coefficient of index `m` is nonzero,
   `m gω ∈ ℤ`. The new disk of the gauge step has the same `W` and `S` at corresponding points, since the change
   of `(ψ, θ, l)` has unit Jacobian and shifts by functions of `ψ` alone.
4. In `HasRadialSplit`, `zero_slope` is immediate and `IsPeriodicFamily.amplitude` follows from `transport`. In
   the non-flat alternative the oscillator law at rate `m ω(0)` uses that all flux derivatives of `ω` vanish at 0.
5. In `HasPressureRows`, `RatesOn` is equivalent to Riccati given `k > 0`, `n ≠ 0`; `CompatibleOn` follows from
   `InGauge` and the alternative of the split (`fluxCoeff ω 1 = fluxCoeff ω 2 = 0` on a plateau).
6. In `HasIncrementsOn`, neither `shape d (m − 1)` nor `beforeFree d m` depends on the pairs of degree `m − 1`:
   `euler` contains `β` only as `q S β`, so they enter it first at degree `m + 1`, and the other two residuals do
   not contain `β`. They enter `terminal` at step `m` directly through `S(uβ, vβ)`. `direct` and `pivot` then
   give `δf = ρ₁/(m(m−1) n k)`, `ΔC_{mi} = ρ_i/(m+1)` for `i ≥ 2` and
   `ΔQ_m = ((m−1) n ρ₀ + Dρ₁ − 2 p_d ρ₁)/(m+1)`, where `ρ_i` are the coefficients of `R H*_{m−1}`.
7. The witnesses are not elementary. The filling clauses for the reflected field need the chart rigidity of 01
   as in X172's and X174's notes; the disks of 18 and 19 need 17 and the gauge step.

## What I did not do

No Lean proof of any clause. No reading of the inner proofs behind [75fd8d98] and [b29712d1], of S6, or of the
M190 pilot beyond what the lane's report says of it. No edit of any Lean file or of the blind reconstruction. No
commit. Files written: this report and, under `swarm/X175/review/`, `check_befe367.txt`, `interfaces.txt`,
`rows_check.py`, `rows_check.txt`, `forcefree_check.py`, `forcefree_check.txt`.
